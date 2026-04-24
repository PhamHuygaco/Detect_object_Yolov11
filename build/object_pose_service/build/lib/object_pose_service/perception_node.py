#!/usr/bin/env python3
"""
Perception service node.

Transform chain (configurable per camera via cameras.yaml):
  1. pixel + depth → camera frame           (deproject)
  2. camera frame → tf_end_frame            (T_cam_to_robot)
  3. tf_end_frame → tf_base_frame           (TF lookup, if needed)

All TF frame names come from cameras.yaml (tf_end_frame, tf_base_frame).
"""
from __future__ import annotations

import itertools
import os
import threading
import time
import traceback

import numpy as np
import yaml

import rclpy
from rclpy.node import Node
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.time import Time
from rclpy.duration import Duration
from geometry_msgs.msg import Point
from object_pose_interfaces.srv import GetObjectPose

from object_pose_service.realsense_camera import RealSenseCamera
from object_pose_service.yolo_detector import YoloDetector, normalize_label
from object_pose_service.pose_estimators import estimate_pose

try:
    import tf2_ros
    HAS_TF2 = True
except ImportError:
    HAS_TF2 = False

# Camera keys used throughout the node
_CAM_KEYS = ('top_cam', 'inhand_cam_left', 'inhand_cam_right')


def _tf_to_matrix(tf_msg) -> np.ndarray:
    """Convert a geometry_msgs TransformStamped → 4×4 numpy matrix."""
    t = tf_msg.transform.translation
    q = tf_msg.transform.rotation
    x, y, z, w = q.x, q.y, q.z, q.w
    R = np.array([
        [1 - 2*(y*y + z*z),  2*(x*y - w*z),      2*(x*z + w*y)],
        [2*(x*y + w*z),      1 - 2*(x*x + z*z),   2*(y*z - w*x)],
        [2*(x*z - w*y),      2*(y*z + w*x),        1 - 2*(x*x + y*y)],
    ], dtype=np.float64)
    T = np.eye(4, dtype=np.float64)
    T[:3, :3] = R
    T[:3, 3] = [t.x, t.y, t.z]
    return T


class PerceptionNode(Node):

    def __init__(self):
        super().__init__('perception_service_node')

        # --- Atomic request counter (thread-safe, no lock needed) ---
        self._req_counter = itertools.count(1)

        # --- Load config ---
        self.declare_parameter('config_file', '')
        config_path = self.get_parameter('config_file').value
        if not config_path:
            from ament_index_python.packages import get_package_share_directory
            pkg = get_package_share_directory('object_pose_service')
            config_path = os.path.join(pkg, 'config', 'cameras.yaml')
        self.get_logger().info(f'Loading config: {config_path}')

        with open(config_path, 'r') as f:
            self.cfg = yaml.safe_load(f)

        # --- YOLO ---
        self.get_logger().info('Loading YOLO model...')
        self._yolo = YoloDetector(self.cfg['yolo'],
                                  self.cfg.get('label_routing', {}))
        # YOLO GPU inference is NOT thread-safe — protect with its own lock.
        self._yolo_lock = threading.Lock()

        # --- Pose estimator configs ---
        self._pose_block_cfg = self.cfg.get('pose_block', {})
        self._pose_medbox_cfg = self.cfg.get('pose_medical_box', {})
        self._pose_bottle_cfg = self.cfg.get('pose_bottle', {})

        # --- Depth offsets ---
        self._depth_offsets = {
            str(sn): (int(v.get('dx', 0)), int(v.get('dy', 0)))
            for sn, v in self.cfg.get('depth_offsets', {}).items()
        }

        # --- TF2 ---
        self._tf_buffer = None
        if HAS_TF2:
            self._tf_buffer = tf2_ros.Buffer()
            self._tf_listener = tf2_ros.TransformListener(self._tf_buffer, self)
            self.get_logger().info('TF2 listener ready')

        # --- Cameras (one lock per camera, protects grab() only) ---
        self._cameras: dict[str, RealSenseCamera] = {}
        self._cam_locks: dict[str, threading.Lock] = {}
        for key in _CAM_KEYS:
            self._open_camera(key)

        # --- Service ---
        cb_group = ReentrantCallbackGroup()
        self.create_service(GetObjectPose, 'get_object_pose',
                            self._handle_request, callback_group=cb_group)

        # --- Startup summary ---
        for key in _CAM_KEYS:
            cam = self._cameras.get(key)
            if cam:
                ext = (f"ON ({cam.tf_end_frame}→{cam.tf_base_frame})"
                       if cam.has_extrinsic else "OFF")
                self.get_logger().info(
                    f'[READY] {key}: serial={cam.serial} extrinsic={ext}')
            else:
                self.get_logger().info(f'[READY] {key}: disabled')

    # ------------------------------------------------------------------
    # Camera init
    # ------------------------------------------------------------------

    def _open_camera(self, cam_key: str):
        cam_cfg = self.cfg.get(cam_key)
        if cam_cfg is None or not cam_cfg.get('enabled', True):
            return

        sn = str(cam_cfg.get('serial_number', ''))
        offset = self._depth_offsets.get(sn, (0, 0))
        cam = RealSenseCamera(cam_cfg, depth_offset=offset)

        if not cam.open():
            self.get_logger().error(f'{cam_key} FAILED to open')
            return

        self._cameras[cam_key] = cam
        self._cam_locks[cam_key] = threading.Lock()

        # Warm-up grab
        color, depth = cam.grab()
        if color is not None:
            valid_depth = int((depth > 0).sum())
            self.get_logger().info(
                f'{cam_key}: {color.shape[1]}×{color.shape[0]}, '
                f'valid_depth={valid_depth}')

    # ------------------------------------------------------------------
    # TF lookup
    # ------------------------------------------------------------------

    def _lookup_tf(self, target: str, source: str) -> np.ndarray | None:
        if self._tf_buffer is None:
            return None
        try:
            msg = self._tf_buffer.lookup_transform(
                target, source, Time(), timeout=Duration(seconds=0.3))
            return _tf_to_matrix(msg)
        except Exception as e:
            self.get_logger().warn(f'TF {target}←{source} failed: {e}')
            return None

    # ------------------------------------------------------------------
    # Service handler
    # ------------------------------------------------------------------

    def _handle_request(self, request, response):
        rid = next(self._req_counter)
        t0 = time.monotonic()

        cam_type = request.camera_type.strip().lower()
        label = request.class_label.strip()
        req_serial = request.serial_number.strip()

        self.get_logger().info(
            f"[REQ#{rid}] camera={cam_type} label='{label}' "
            f"serial='{req_serial or 'default'}'")

        try:
            result = self._process(cam_type, label, req_serial, rid)
        except Exception as e:
            result = None
            self.get_logger().error(
                f'[REQ#{rid}] exception: {e}\n{traceback.format_exc()}')

        dt_ms = (time.monotonic() - t0) * 1000.0

        if result is not None:
            cam = self._cameras[result['cam_key']]
            response.success = True
            response.class_label = result['label']
            response.camera_name = cam.camera_name
            response.serial_number = cam.serial
            response.axis = result['frame']
            response.center = Point(
                x=result['x'], y=result['y'], z=result['z'])
            response.error_message = ''
            self.get_logger().info(
                f"[RESP#{rid}] OK label={result['label']} "
                f"frame={result['frame']} "
                f"xyz=({result['x']:.6f}, {result['y']:.6f}, "
                f"{result['z']:.6f}) ({dt_ms:.1f}ms)")
        else:
            response.success = False
            response.error_message = (
                f"Detection/estimation failed for '{label}' "
                f"on camera='{cam_type}'")
            self.get_logger().warn(
                f"[RESP#{rid}] FAIL ({dt_ms:.1f}ms)")

        return response

    # ------------------------------------------------------------------
    # Core pipeline: grab → detect → estimate → TF
    # ------------------------------------------------------------------

    def _process(self, cam_type: str, label: str, req_serial: str,
                 rid: int) -> dict | None:
        # 1. Resolve camera
        cam_key = self._resolve_camera(cam_type, req_serial)
        if cam_key is None:
            self.get_logger().warn(
                f"[REQ#{rid}] camera unavailable: "
                f"type='{cam_type}' serial='{req_serial}'")
            return None
        cam = self._cameras[cam_key]

        # 2. Grab frame — camera lock held ONLY during hardware grab
        with self._cam_locks[cam_key]:
            color, depth = cam.grab()
        if color is None or depth is None:
            self.get_logger().warn(
                f'[REQ#{rid}] grab failed on {cam.camera_name}')
            return None

        # 3. YOLO detection — separate lock (GPU not thread-safe)
        allowed_labels = self._get_allowed_labels(label)
        with self._yolo_lock:
            detections = self._yolo.detect(color)

        matches = sorted(
            [d for d in detections if d.norm_label in allowed_labels],
            key=lambda d: d.confidence, reverse=True)

        if not matches:
            all_detected = [d.raw_label for d in detections]
            self.get_logger().warn(
                f"[REQ#{rid}] '{label}' not found. Detected: {all_detected}")
            return None
        det = matches[0]

        # 4. Pose estimation (pure compute, no lock needed)
        pose = estimate_pose(
            cam, color, depth, det, cam_key,
            self._pose_block_cfg, self._pose_medbox_cfg,
            self._pose_bottle_cfg)
        if pose is None:
            self.get_logger().warn(
                f"[REQ#{rid}] pose estimation returned None for '{label}'")
            return None

        x, y, z = pose.x, pose.y, pose.z
        output_frame = pose.frame
        self.get_logger().info(
            f"[POSE#{rid}] method={pose.method} frame={output_frame} "
            f"xyz=({x:.6f}, {y:.6f}, {z:.6f})")

        # 5. TF transform: tf_end_frame → tf_base_frame (if needed)
        if cam.needs_tf:
            T = self._lookup_tf(cam.tf_base_frame, cam.tf_end_frame)
            if T is not None:
                p = T @ np.array([x, y, z, 1.0])
                x, y, z = float(p[0]), float(p[1]), float(p[2])
                output_frame = cam.tf_base_frame
                self.get_logger().info(
                    f"[TF#{rid}] {cam.tf_end_frame}→{cam.tf_base_frame}: "
                    f"xyz=({x:.6f}, {y:.6f}, {z:.6f})")
            else:
                self.get_logger().warn(
                    f"[TF#{rid}] lookup failed, keeping {output_frame}")

        return {
            'cam_key': cam_key,
            'label': det.raw_label,
            'x': x, 'y': y, 'z': z,
            'frame': output_frame,
        }

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _resolve_camera(self, cam_type: str,
                        req_serial: str) -> str | None:
        """Map request camera type + serial → internal camera key."""
        if cam_type in ('top', 'top_cam'):
            key = 'top_cam'
            if key not in self._cameras:
                return None
            if req_serial and req_serial not in ('default',
                                                  self._cameras[key].serial):
                return None
            return key

        if cam_type in ('inhand', 'inhand_cam'):
            candidates = [k for k in ('inhand_cam_left', 'inhand_cam_right')
                          if k in self._cameras]
            if not candidates:
                return None
            if req_serial and req_serial != 'default':
                for k in candidates:
                    if self._cameras[k].serial == req_serial:
                        return k
                return None
            # Only auto-resolve if exactly one inhand camera
            return candidates[0] if len(candidates) == 1 else None

        # Direct key (e.g. "inhand_cam_right")
        return cam_type if cam_type in self._cameras else None

    @staticmethod
    def _get_allowed_labels(label: str) -> list[str]:
        """Return the list of YOLO norm_labels that satisfy this request."""
        req = normalize_label(label)
        mapping = {
            'medical_box':       ['medical_box'],
            'medical_box_small': ['medical_box_small'],
            'block':             ['block', 'block1', 'block2'],
            'block1':            ['block1'],
            'block2':            ['block2'],
            'saline_bottle':     ['saline_bottle'],
        }
        return mapping.get(req, [req])

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def destroy_node(self):
        for cam in self._cameras.values():
            cam.close()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = PerceptionNode()
    executor = MultiThreadedExecutor(num_threads=4)
    executor.add_node(node)
    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
