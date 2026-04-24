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
        self.dx, self.dy = depth_offset
        self.pipeline = None
        self.profile = None
        self.align = None
        self.depth_scale = None
        self.spatial = None
        self.temporal = None
        self.hole_fill = None
        self.last_color: Optional[np.ndarray] = None
        self.last_depth: Optional[np.ndarray] = None

    @property
    def fx(self): return float(self.cfg['fx'])
    @property
    def fy(self): return float(self.cfg['fy'])
    @property
    def cx(self): return float(self.cfg['cx'])
    @property
    def cy(self): return float(self.cfg['cy'])
    @property
    def serial(self): return str(self.cfg.get('serial_number', ''))
    @property
    def frame_id(self): return str(self.cfg.get('camera_frame', 'optical'))
    @property
    def camera_name(self): return str(self.cfg.get('camera_name', 'camera'))

    def open(self) -> bool:
        if not HAS_RS:
            print(f"[Camera] mock mode for {self.camera_name}")
            return True
        try:
            self.pipeline = rs.pipeline()
            config = rs.config()
            if self.serial:
                config.enable_device(self.serial)
            w = int(self.cfg['width']); h = int(self.cfg['height']); fps = int(self.cfg['fps'])
            dw = int(self.cfg.get('depth_width', w)); dh = int(self.cfg.get('depth_height', h))
            config.enable_stream(rs.stream.color, w, h, rs.format.bgr8, fps)
            config.enable_stream(rs.stream.depth, dw, dh, rs.format.z16, fps)
            self.profile = self.pipeline.start(config)
            self.align = rs.align(rs.stream.color)
            self.depth_scale = float(self.profile.get_device().first_depth_sensor().get_depth_scale())
            if self.cfg.get('depth_filters', False):
                if self.cfg.get('spatial_iters'):
                    self.spatial = rs.spatial_filter()
                    self.spatial.set_option(rs.option.filter_magnitude, float(self.cfg['spatial_iters']))
                    self.spatial.set_option(rs.option.filter_smooth_alpha, float(self.cfg['spatial_alpha']))
                    self.spatial.set_option(rs.option.filter_smooth_delta, float(self.cfg['spatial_delta']))
                if self.cfg.get('temporal_alpha'):
                    self.temporal = rs.temporal_filter()
                    self.temporal.set_option(rs.option.filter_smooth_alpha, float(self.cfg['temporal_alpha']))
                if self.cfg.get('hole_fill_mode') is not None:
                    self.hole_fill = rs.hole_filling_filter(int(self.cfg['hole_fill_mode']))
            intr = self.profile.get_stream(rs.stream.color).as_video_stream_profile().get_intrinsics()
            self.cfg['fx'] = intr.fx; self.cfg['fy'] = intr.fy; self.cfg['cx'] = intr.ppx; self.cfg['cy'] = intr.ppy
            for _ in range(10):
                self.pipeline.wait_for_frames(timeout_ms=1000)
            return True
        except Exception as e:
            print(f"[Camera] open FAILED for {self.camera_name}: {e}")
            self.close()
            return False

    def clear_request_state(self):
        self.last_color = None
        self.last_depth = None

    def close(self):
        if self.pipeline is not None:
            try:
                self.pipeline.stop()
            except Exception:
                pass
            self.pipeline = None

    def grab(self) -> Tuple[Optional[np.ndarray], Optional[np.ndarray]]:
        if not HAS_RS or self.pipeline is None:
            return self._mock()
        try:
            frames = self.pipeline.wait_for_frames(timeout_ms=1000)
            frames = self.align.process(frames)
            cf = frames.get_color_frame(); df = frames.get_depth_frame()
            if not cf or not df:
                return None, None
            if self.spatial: df = self.spatial.process(df)
            if self.temporal: df = self.temporal.process(df)
            if self.hole_fill: df = self.hole_fill.process(df)
            color = np.asanyarray(cf.get_data())
            depth_m = np.asanyarray(df.get_data()).astype(np.float32) * self.depth_scale
            if self.dx != 0 or self.dy != 0:
                depth_m = self._shift_depth(depth_m, self.dx, self.dy)
            mn = float(self.cfg.get('min_depth', 0.01)); mx = float(self.cfg.get('max_depth', 5.0))
            depth_m[(depth_m < mn) | (depth_m > mx)] = 0.0
            self.last_color = color; self.last_depth = depth_m
            return color, depth_m
        except Exception as e:
            print(f"[Camera] grab error on {self.camera_name}: {e}")
            return None, None

    def deproject(self, u: float, v: float, d: float) -> np.ndarray:
        return np.array([(u - self.cx) / self.fx * d, (v - self.cy) / self.fy * d, d], dtype=np.float64)

    def windowed_depth(self, depth: np.ndarray, mask: np.ndarray, u: float, v: float) -> Optional[float]:
        win = int(self.cfg.get('center_depth_window_px', 5))
        h, w = depth.shape[:2]
        mn = float(self.cfg.get('min_depth', 0.01))
        u0, u1 = max(0, int(u) - win), min(w, int(u) + win + 1)
        v0, v1 = max(0, int(v) - win), min(h, int(v) + win + 1)
        patch_d = depth[v0:v1, u0:u1]
        patch_m = mask[v0:v1, u0:u1]
        valid = patch_d[(patch_m > 0) & (patch_d > mn)]
        if len(valid) >= 3:
            return float(np.median(valid))
        all_v = depth[(mask > 0) & (depth > mn)]
        return float(np.median(all_v)) if len(all_v) > 10 else None

    def deproject_mask(self, depth: np.ndarray, mask: np.ndarray) -> np.ndarray:
        ys, xs = np.where((mask > 0) & (depth > 0))
        if len(xs) == 0:
            return np.zeros((0, 3), np.float32)
        ds = depth[ys, xs]
        return np.column_stack([
            (xs.astype(np.float32) - self.cx) / self.fx * ds,
            (ys.astype(np.float32) - self.cy) / self.fy * ds,
            ds,
        ]).astype(np.float32)

    @staticmethod
    def _shift_depth(depth: np.ndarray, dx: int, dy: int) -> np.ndarray:
        h, w = depth.shape[:2]
        out = np.zeros_like(depth)
        sx0, sx1 = max(0, -dx), min(w, w - dx)
        sy0, sy1 = max(0, -dy), min(h, h - dy)
        dx0, dx1 = max(0, dx), min(w, w + dx)
        dy0, dy1 = max(0, dy), min(h, h + dy)
        out[dy0:dy1, dx0:dx1] = depth[sy0:sy1, sx0:sx1]
        return out

    def _mock(self):
        h, w = int(self.cfg['height']), int(self.cfg['width'])
        c = np.zeros((h, w, 3), np.uint8)
        d = np.zeros((h, w), np.float32)
        self.last_color, self.last_depth = c, d
        return c, d
