"""
RealSense camera wrapper with optional extrinsic calibration.

deproject() and deproject_mask() ALWAYS return camera optical frame.
Extrinsic is applied separately via cam_to_robot().

Config fields:
  use_extrinsic   : bool   — enable/disable extrinsic transform
  T_cam_to_robot  : 4×4    — camera optical → tf_end_frame
  tf_end_frame    : str    — TF frame that T_cam_to_robot maps to
  tf_base_frame   : str    — TF frame for final output
"""
from __future__ import annotations

import numpy as np
from typing import Optional, Tuple

try:
    import pyrealsense2 as rs
    HAS_RS = True
except ImportError:
    HAS_RS = False


class RealSenseCamera:

    def __init__(self, cfg: dict, depth_offset: Tuple[int, int] = (0, 0)):
        self.cfg = dict(cfg)
        self._dx, self._dy = depth_offset

        # Hardware handles
        self._pipeline = None
        self._align = None
        self._depth_scale: float = 1.0

        # Post-processing filters (created in open() if configured)
        self._spatial = None
        self._temporal = None
        self._hole_fill = None

        # --- Extrinsic ---
        self.use_extrinsic = bool(cfg.get('use_extrinsic', False))
        self.tf_end_frame = str(cfg.get('tf_end_frame', ''))
        self.tf_base_frame = str(cfg.get('tf_base_frame', 'base_link'))

        T = cfg.get('T_cam_to_robot')
        if T is not None and self.use_extrinsic:
            self._T = np.array(T, dtype=np.float64).reshape(4, 4)
            self._R_ext = self._T[:3, :3]
            self._t_ext = self._T[:3, 3]
        else:
            self._T = None
            self._R_ext = None
            self._t_ext = None

    # ------------------------------------------------------------------
    # Properties
    # ------------------------------------------------------------------

    @property
    def fx(self) -> float:
        return float(self.cfg['fx'])

    @property
    def fy(self) -> float:
        return float(self.cfg['fy'])

    @property
    def cx(self) -> float:
        return float(self.cfg['cx'])

    @property
    def cy(self) -> float:
        return float(self.cfg['cy'])

    @property
    def serial(self) -> str:
        return str(self.cfg.get('serial_number', ''))

    @property
    def frame_id(self) -> str:
        return str(self.cfg.get('camera_frame', 'optical'))

    @property
    def camera_name(self) -> str:
        return str(self.cfg.get('camera_name', 'camera'))

    @property
    def has_extrinsic(self) -> bool:
        return self.use_extrinsic and self._T is not None

    @property
    def needs_tf(self) -> bool:
        """True when TF lookup is needed (end_frame ≠ base_frame)."""
        return self.has_extrinsic and self.tf_end_frame != self.tf_base_frame

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def open(self) -> bool:
        if not HAS_RS:
            print(f"[Camera] mock mode for {self.camera_name}")
            return True
        try:
            self._pipeline = rs.pipeline()
            config = rs.config()
            if self.serial:
                config.enable_device(self.serial)

            w = int(self.cfg['width'])
            h = int(self.cfg['height'])
            fps = int(self.cfg['fps'])
            dw = int(self.cfg.get('depth_width', w))
            dh = int(self.cfg.get('depth_height', h))

            config.enable_stream(rs.stream.color, w, h, rs.format.bgr8, fps)
            config.enable_stream(rs.stream.depth, dw, dh, rs.format.z16, fps)

            profile = self._pipeline.start(config)
            self._align = rs.align(rs.stream.color)
            self._depth_scale = float(
                profile.get_device().first_depth_sensor().get_depth_scale())

            self._init_filters()

            # Overwrite intrinsics from hardware (unless using yaml values)
            if not self.cfg.get('use_yaml_intrinsics', False):
                intr = (profile.get_stream(rs.stream.color)
                        .as_video_stream_profile().get_intrinsics())
                self.cfg['fx'] = intr.fx
                self.cfg['fy'] = intr.fy
                self.cfg['cx'] = intr.ppx
                self.cfg['cy'] = intr.ppy

            # Warm-up frames (let auto-exposure settle)
            for _ in range(10):
                self._pipeline.wait_for_frames(timeout_ms=1000)

            ext_str = (f"ON ({self.tf_end_frame}→{self.tf_base_frame})"
                       if self.has_extrinsic else "OFF")
            print(f"[Camera] {self.camera_name} opened | "
                  f"serial={self.serial} | extrinsic={ext_str} | "
                  f"fx={self.fx:.1f}")
            return True

        except Exception as e:
            print(f"[Camera] open FAILED for {self.camera_name}: {e}")
            self.close()
            return False

    def close(self):
        if self._pipeline is not None:
            try:
                self._pipeline.stop()
            except Exception:
                pass
            self._pipeline = None

    # ------------------------------------------------------------------
    # Frame acquisition
    # ------------------------------------------------------------------

    def grab(self) -> Tuple[Optional[np.ndarray], Optional[np.ndarray]]:
        """Grab aligned color + depth.  Returns (color_bgr, depth_m)."""
        if not HAS_RS or self._pipeline is None:
            return self._mock()
        try:
            frames = self._pipeline.wait_for_frames(timeout_ms=1000)
            frames = self._align.process(frames)
            cf = frames.get_color_frame()
            df = frames.get_depth_frame()
            if not cf or not df:
                return None, None

            if self._spatial:
                df = self._spatial.process(df)
            if self._temporal:
                df = self._temporal.process(df)
            if self._hole_fill:
                df = self._hole_fill.process(df)

            color = np.asanyarray(cf.get_data())
            depth_m = (np.asanyarray(df.get_data()).astype(np.float32)
                       * self._depth_scale)

            if self._dx != 0 or self._dy != 0:
                depth_m = _shift_depth(depth_m, self._dx, self._dy)

            mn = float(self.cfg.get('min_depth', 0.01))
            mx = float(self.cfg.get('max_depth', 5.0))
            depth_m[(depth_m < mn) | (depth_m > mx)] = 0.0

            return color, depth_m

        except Exception as e:
            print(f"[Camera] grab error on {self.camera_name}: {e}")
            return None, None

    # ------------------------------------------------------------------
    # 3-D geometry
    # ------------------------------------------------------------------

    def deproject(self, u: float, v: float, d: float) -> np.ndarray:
        """Pixel (u,v) + depth → 3D point in CAMERA frame."""
        return np.array([
            (u - self.cx) / self.fx * d,
            (v - self.cy) / self.fy * d,
            d,
        ], dtype=np.float64)

    def deproject_mask(self, depth: np.ndarray,
                       mask: np.ndarray) -> np.ndarray:
        """Deproject all masked pixels → N×3 in CAMERA frame."""
        ys, xs = np.where((mask > 0) & (depth > 0))
        if len(xs) == 0:
            return np.zeros((0, 3), np.float32)
        ds = depth[ys, xs]
        return np.column_stack([
            (xs.astype(np.float32) - self.cx) / self.fx * ds,
            (ys.astype(np.float32) - self.cy) / self.fy * ds,
            ds,
        ]).astype(np.float32)

    def windowed_depth(self, depth: np.ndarray, mask: np.ndarray,
                       u: float, v: float) -> Optional[float]:
        """Median depth in a small window around (u,v), masked.
        Falls back to whole-mask median if the window has too few pixels."""
        win = int(self.cfg.get('center_depth_window_px', 5))
        h, w = depth.shape[:2]
        mn = float(self.cfg.get('min_depth', 0.01))

        u0 = max(0, int(u) - win)
        u1 = min(w, int(u) + win + 1)
        v0 = max(0, int(v) - win)
        v1 = min(h, int(v) + win + 1)

        patch_d = depth[v0:v1, u0:u1]
        patch_m = mask[v0:v1, u0:u1]
        valid = patch_d[(patch_m > 0) & (patch_d > mn)]
        if len(valid) >= 3:
            return float(np.median(valid))

        # Fallback: whole mask
        all_valid = depth[(mask > 0) & (depth > mn)]
        if len(all_valid) > 10:
            return float(np.median(all_valid))
        return None

    def cam_to_robot(self, p_cam: np.ndarray) -> np.ndarray:
        """Transform point: camera frame → tf_end_frame."""
        if self.has_extrinsic:
            return self._R_ext @ p_cam + self._t_ext
        return p_cam

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _init_filters(self):
        """Create depth post-processing filters from config."""
        if not self.cfg.get('depth_filters', False):
            return
        if self.cfg.get('spatial_iters'):
            self._spatial = rs.spatial_filter()
            self._spatial.set_option(
                rs.option.filter_magnitude,
                float(self.cfg['spatial_iters']))
            self._spatial.set_option(
                rs.option.filter_smooth_alpha,
                float(self.cfg['spatial_alpha']))
            self._spatial.set_option(
                rs.option.filter_smooth_delta,
                float(self.cfg['spatial_delta']))
        if self.cfg.get('temporal_alpha'):
            self._temporal = rs.temporal_filter()
            self._temporal.set_option(
                rs.option.filter_smooth_alpha,
                float(self.cfg['temporal_alpha']))
        if self.cfg.get('hole_fill_mode') is not None:
            self._hole_fill = rs.hole_filling_filter(
                int(self.cfg['hole_fill_mode']))

    def _mock(self):
        h = int(self.cfg['height'])
        w = int(self.cfg['width'])
        return (np.zeros((h, w, 3), np.uint8),
                np.zeros((h, w), np.float32))


# ------------------------------------------------------------------
# Module-level utility
# ------------------------------------------------------------------

def _shift_depth(depth: np.ndarray, dx: int, dy: int) -> np.ndarray:
    """Shift depth map by (dx, dy) pixels, zero-filling the border."""
    h, w = depth.shape[:2]
    out = np.zeros_like(depth)

    # Source region
    sx0 = max(0, -dx)
    sx1 = min(w, w - dx)
    sy0 = max(0, -dy)
    sy1 = min(h, h - dy)

    # Destination region
    dx0 = max(0, dx)
    dx1 = min(w, w + dx)
    dy0 = max(0, dy)
    dy1 = min(h, h + dy)

    out[dy0:dy1, dx0:dx1] = depth[sy0:sy1, sx0:sx1]
    return out
