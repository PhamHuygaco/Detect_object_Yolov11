#!/usr/bin/env python3
"""
Verify extrinsic calibration on a LIVE robot.

Place a fixed object in the workspace. Move the robot to different poses.
At each pose, detect the object and compute its position in base_link.
If calibration is correct, all positions should be the SAME.

Usage:
  1. Place an object (e.g. saline bottle) in a fixed position
  2. Run: python3 verify_extrinsic_live.py
  3. Move robot to different poses, press ENTER at each pose
  4. After 5+ poses, press 'q' to see results

Good result: max deviation < 20mm
OK result:   max deviation < 40mm
Bad result:  max deviation > 40mm → re-calibrate
"""
import sys
import numpy as np
import rclpy
from rclpy.node import Node
from rclpy.time import Time
from rclpy.duration import Duration

try:
    import tf2_ros
except ImportError:
    print("ERROR: tf2_ros required"); sys.exit(1)


def tf_to_matrix(tf_msg):
    t = tf_msg.transform.translation
    q = tf_msg.transform.rotation
    x, y, z, w = q.x, q.y, q.z, q.w
    R = np.array([
        [1-2*(y*y+z*z), 2*(x*y-w*z), 2*(x*z+w*y)],
        [2*(x*y+w*z), 1-2*(x*x+z*z), 2*(y*z-w*x)],
        [2*(x*z-w*y), 2*(y*z+w*x), 1-2*(x*x+y*y)]])
    T = np.eye(4); T[:3, :3] = R; T[:3, 3] = [t.x, t.y, t.z]
    return T


class ExtrinsicVerifier(Node):
    def __init__(self):
        super().__init__('extrinsic_verifier')
        self.tf_buffer = tf2_ros.Buffer()
        self.tf_listener = tf2_ros.TransformListener(self.tf_buffer, self)

    def get_tf(self, target, source):
        try:
            tf_msg = self.tf_buffer.lookup_transform(target, source, Time(), timeout=Duration(seconds=1.0))
            return tf_to_matrix(tf_msg)
        except Exception as e:
            self.get_logger().warn(f'TF lookup {target}←{source} failed: {e}')
            return None


def main():
    rclpy.init()
    node = ExtrinsicVerifier()

    # Config
    tf_base = "base_link"
    tf_end = "forearm_r"

    T_cam_to_end = np.array([
        [-0.99958, -0.00646439, 0.02824936, -0.01038695],
        [-0.02803542, -0.03108634, -0.99912344, -0.22020065],
        [0.00733689, -0.9994958, 0.03089205, 0.12231286],
        [0.0, 0.0, 0.0, 1.0]], dtype=np.float64)

    print("=" * 60)
    print("EXTRINSIC CALIBRATION LIVE VERIFICATION")
    print("=" * 60)
    print(f"TF chain: camera → {tf_end} → {tf_base}")
    print()
    print("Instructions:")
    print("  1. Place a FIXED object in the workspace (don't move it!)")
    print("  2. Point the right arm camera at the object")
    print("  3. Enter the object's camera-frame coordinates when prompted")
    print("     (get these from service call with use_extrinsic=false)")
    print("  4. Move robot to a new pose, repeat")
    print("  5. Enter 'q' when done (need 5+ measurements)")
    print()

    import time
    time.sleep(1.0)
    rclpy.spin_once(node, timeout_sec=0.5)

    positions_base = []
    pose_count = 0

    while True:
        cmd = input(f"\n[Pose #{pose_count+1}] Enter camera-frame coords 'x y z' (or 'q' to finish): ").strip()
        if cmd.lower() == 'q':
            break

        try:
            parts = cmd.replace(',', ' ').split()
            x_cam, y_cam, z_cam = float(parts[0]), float(parts[1]), float(parts[2])
        except (ValueError, IndexError):
            print("  Invalid input. Enter 3 numbers: x y z"); continue

        rclpy.spin_once(node, timeout_sec=0.1)
        T_base_end = node.get_tf(tf_base, tf_end)
        if T_base_end is None:
            print(f"  ERROR: Cannot lookup TF {tf_base}←{tf_end}"); continue

        # camera → forearm_r → base_link
        p_cam = np.array([x_cam, y_cam, z_cam, 1.0])
        p_end = T_cam_to_end @ p_cam
        p_base = T_base_end @ p_end

        positions_base.append(p_base[:3])
        pose_count += 1

        t_end = T_base_end[:3, 3]
        print(f"  Camera:    [{x_cam:+.4f}, {y_cam:+.4f}, {z_cam:+.4f}]")
        print(f"  Forearm_r: [{p_end[0]:+.4f}, {p_end[1]:+.4f}, {p_end[2]:+.4f}]")
        print(f"  Base_link: [{p_base[0]:+.4f}, {p_base[1]:+.4f}, {p_base[2]:+.4f}]")
        print(f"  (robot at: [{t_end[0]:+.4f}, {t_end[1]:+.4f}, {t_end[2]:+.4f}])")

    if len(positions_base) < 2:
        print("\nNeed at least 2 measurements!"); return

    positions_base = np.array(positions_base)
    mean_pos = positions_base.mean(axis=0)
    std_pos = positions_base.std(axis=0)
    max_dev = np.max(np.linalg.norm(positions_base - mean_pos, axis=1))

    print()
    print("=" * 60)
    print("VERIFICATION RESULT")
    print("=" * 60)
    print(f"  Measurements:     {len(positions_base)}")
    print(f"  Mean position:    [{mean_pos[0]:+.4f}, {mean_pos[1]:+.4f}, {mean_pos[2]:+.4f}]")
    print(f"  Std per axis (m): [{std_pos[0]:.4f}, {std_pos[1]:.4f}, {std_pos[2]:.4f}]")
    print(f"  Max deviation:    {max_dev*1000:.1f} mm")
    print()

    if max_dev < 0.020:
        print("  EXCELLENT: < 20mm — calibration is accurate!")
    elif max_dev < 0.040:
        print("  GOOD: < 40mm — usable for most pick-and-place")
    else:
        print("  BAD: > 40mm — consider re-calibrating")
        print("  Check: board was fixed? enough poses? platform rotated?")

    print()
    print("Individual measurements in base_link:")
    for i, p in enumerate(positions_base):
        dev = np.linalg.norm(p - mean_pos) * 1000
        print(f"  #{i+1}: [{p[0]:+.4f}, {p[1]:+.4f}, {p[2]:+.4f}]  dev={dev:.1f}mm")

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
