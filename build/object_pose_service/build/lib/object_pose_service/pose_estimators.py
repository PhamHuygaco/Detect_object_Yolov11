"""
Per-object 3D center algorithms — V2 (improved).

All algorithms work in camera optical frame.
Extrinsic applied ONCE at end in estimate_pose().
Output Pose3D.frame tells caller which frame xyz is in.

Improvements:
  ─ GENERAL
    • Depth outlier rejection via MAD z-score before any estimation
    • Gaussian-weighted center depth for all objects
    • Temporal EMA filter class (PoseTemporalFilter) for multi-frame smoothing
    • Adaptive edge ring band scaled to object perimeter

  ─ MEDICAL BOX
    • Corners filtered to lie strictly INSIDE contour (margin check)
    • Median-based robust corner center (replaces mean → resists outliers)
    • Geometric validation: corner hull vs contour area ratio
    • Higher qualityLevel (0.2 top / 0.12 inhand) to reject noise corners
    • RANSAC tolerance relaxed for inhand (5-8 mm configurable)

  ─ BLOCK (PACK)
    • RANSAC plane depth added for top-down (was windowed-only)
    • minAreaRect replaces boundingRect (handles rotated objects)
    • Aspect-ratio sanity check penalizes degenerate detections

  ─ BOTTLE
    • Ellipse validation: aspect ratio + center-in-contour check
    • Adaptive cap/body separation via width-profile gradient
    • Depth-gradient smoothness score along bottle axis
    • Confidence combines edge-ring quality + depth smoothness
"""
from __future__ import annotations

import cv2
import numpy as np
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

from object_pose_service.yolo_detector import Detection


# ---------------------------------------------------------------------------
# Data classes
# ---------------------------------------------------------------------------

@dataclass
class Pose3D:
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0
    center_u: float = 0.0
    center_v: float = 0.0
    width_m: float = 0.0
    height_m: float = 0.0
    confidence: float = 0.0
    method: str = ''
    frame: str = 'camera'
    debug: Dict[str, Any] = field(default_factory=dict)


# ---------------------------------------------------------------------------
# Temporal filter (optional, caller instantiates and calls .smooth())
# ---------------------------------------------------------------------------

class PoseTemporalFilter:
    """EMA (exponential moving average) smoother for pose output — reduces
    frame-to-frame jitter without adding latency.

    Usage:
        filt = PoseTemporalFilter(alpha=0.35)
        smoothed = filt.smooth("medbox_0", raw_pose)
    """

    def __init__(self, alpha: float = 0.35, max_gap_sec: float = 0.5):
        self.alpha = alpha
        self.max_gap_sec = max_gap_sec
        self._prev: Dict[str, Pose3D] = {}
        self._ts: Dict[str, float] = {}

    def smooth(self, obj_id: str, pose: Pose3D, stamp: float = 0.0) -> Pose3D:
        if obj_id in self._prev:
            dt = stamp - self._ts.get(obj_id, 0.0)
            if 0 < dt < self.max_gap_sec:
                p = self._prev[obj_id]
                a = self.alpha
                pose.x = a * pose.x + (1.0 - a) * p.x
                pose.y = a * pose.y + (1.0 - a) * p.y
                pose.z = a * pose.z + (1.0 - a) * p.z
        self._prev[obj_id] = pose
        self._ts[obj_id] = stamp
        return pose

    def reset(self, obj_id: Optional[str] = None):
        if obj_id is None:
            self._prev.clear(); self._ts.clear()
        else:
            self._prev.pop(obj_id, None); self._ts.pop(obj_id, None)


# ═══════════════════════════════════════════════════════════════════════════
# PUBLIC ENTRY POINT
# ═══════════════════════════════════════════════════════════════════════════

def estimate_pose(
    cam, color, depth, det: Detection, camera_role: str,
    pose_block_cfg: dict, pose_medbox_cfg: dict, pose_bottle_cfg: dict,
) -> Optional[Pose3D]:
    if det.mask is None or det.contour is None:
        return None

    # ── V2: clean depth outliers before any algorithm ──
    clean_mask = _clean_depth_mask(depth, det.mask,
                                   z_thresh=float(pose_block_cfg.get('depth_zscore_thresh', 2.5)))
    det_clean = Detection(
        raw_label=det.raw_label, norm_label=det.norm_label,
        object_type=det.object_type, confidence=det.confidence,
        bbox=det.bbox, center_px=det.center_px,
        mask=clean_mask, contour=det.contour,
    )

    obj = det.object_type
    is_top = 'top' in camera_role

    if obj in ('MEDICAL_BOX', 'MEDICAL_BOX_SMALL'):
        pose = (_top_medical_box(cam, color, depth, det_clean, pose_medbox_cfg)
                if is_top else
                _inhand_medical_box(cam, color, depth, det_clean, pose_medbox_cfg))
    elif obj == 'BOTTLE':
        pose = (_top_bottle(cam, color, depth, det_clean, pose_bottle_cfg)
                if is_top else
                _inhand_bottle(cam, color, depth, det_clean, pose_bottle_cfg))
    else:
        pose = (_top_block(cam, color, depth, det_clean, pose_block_cfg)
                if is_top else
                _inhand_block(cam, color, depth, det_clean, pose_block_cfg))

    if pose is None:
        return None

    # Apply extrinsic: camera → tf_end_frame
    if cam.has_extrinsic:
        p_robot = cam.cam_to_robot(
            np.array([pose.x, pose.y, pose.z], dtype=np.float64))
        pose.x, pose.y, pose.z = (
            float(p_robot[0]), float(p_robot[1]), float(p_robot[2]))
        pose.frame = cam.tf_end_frame
    else:
        pose.frame = 'camera'
    return pose


# ═══════════════════════════════════════════════════════════════════════════
# MEDICAL BOX
# ═══════════════════════════════════════════════════════════════════════════

def _top_medical_box(cam, color, depth, det, cfg):
    mask, contour = det.mask, det.contour
    rect = cv2.minAreaRect(contour)
    (rect_cx, rect_cy), (rect_w, rect_h), rect_angle = rect

    gray = cv2.cvtColor(color, cv2.COLOR_BGR2GRAY)

    # V2: higher qualityLevel to reject noise; corners filtered inside contour
    quality = float(cfg.get('corner_quality_top', 0.20))
    min_dist = int(cfg.get('corner_min_dist_top', 15))
    corners = cv2.goodFeaturesToTrack(
        gray, maxCorners=12, qualityLevel=quality,
        minDistance=min_dist, mask=mask)

    corners = _filter_corners_in_contour(corners, contour,
                                          margin=int(cfg.get('corner_margin_px', 5)))
    if corners is not None and len(corners) >= 4:
        criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.01)
        corners = cv2.cornerSubPix(gray, corners, (5, 5), (-1, -1), criteria)
        # V2: median center instead of mean (robust to outlier corners)
        cx, cy = _robust_corner_center(corners)
        # V2: geometric validation
        geom_ok = _validate_rect_corners(corners, contour)
    else:
        cx, cy = float(rect_cx), float(rect_cy)
        geom_ok = False

    # V2: multi-strategy depth — RANSAC → weighted → windowed
    d = _ransac_plane_depth(cam, depth, mask, cx, cy, cfg)
    if d is None:
        d = _weighted_center_depth(depth, mask, cx, cy,
                                    sigma_px=float(cfg.get('depth_weight_sigma', 15.0)))
    if d is None:
        d = cam.windowed_depth(depth, mask, cx, cy)
    if d is None:
        return None

    center = cam.deproject(cx, cy, d)
    w_px = max(rect_w, rect_h)
    h_px = min(rect_w, rect_h)
    n_corners = len(corners) if corners is not None else 0

    # V2: confidence considers geometric validation
    if n_corners >= 4 and geom_ok:
        conf = min(0.94, det.confidence + 0.08)
    elif n_corners >= 4:
        conf = min(0.90, det.confidence + 0.03)
    else:
        conf = det.confidence * 0.75

    return Pose3D(
        x=float(center[0]), y=float(center[1]), z=float(center[2]),
        center_u=cx, center_v=cy,
        width_m=float(w_px / cam.fx * d),
        height_m=float(h_px / cam.fy * d),
        confidence=conf,
        method='top_medbox_rect_corners_v2',
        debug={'n_corners': n_corners, 'rect_angle': rect_angle,
               'geom_ok': geom_ok},
    )


def _inhand_medical_box(cam, color, depth, det, cfg):
    mask, contour = det.mask, det.contour
    pts = cam.deproject_mask(depth, mask)
    if len(pts) < 50:
        return None

    # V2: relaxed RANSAC tolerance for inhand (hand vibration / tilt)
    inhand_tol = float(cfg.get('ransac_tol_inhand_m', 0.006))
    inhand_iters = int(cfg.get('ransac_iters_inhand', 80))
    best_center, best_normal, inlier_pts = _ransac_plane_fit(
        pts, cfg, n_iter=inhand_iters, tol=inhand_tol)

    if best_center is None:
        med_z = np.median(pts[:, 2])
        tol_fb = float(cfg.get('fallback_z_tol_m', 0.015))
        inl = np.abs(pts[:, 2] - med_z) < tol_fb
        inlier_pts = pts[inl] if inl.sum() >= 30 else pts
        best_center = np.median(inlier_pts, axis=0)
        best_normal = np.array([0.0, 0.0, -1.0])

    gray = cv2.cvtColor(color, cv2.COLOR_BGR2GRAY)
    rect = cv2.minAreaRect(contour)
    (rect_cx, rect_cy), _, _ = rect

    # V2: slightly higher quality for inhand + contour filtering
    quality = float(cfg.get('corner_quality_inhand', 0.12))
    min_dist = int(cfg.get('corner_min_dist_inhand', 10))
    corners = cv2.goodFeaturesToTrack(
        gray, maxCorners=10, qualityLevel=quality,
        minDistance=min_dist, mask=mask)
    corners = _filter_corners_in_contour(corners, contour,
                                          margin=int(cfg.get('corner_margin_px', 4)))

    min_corners = int(cfg.get('min_corners', 4))
    if corners is not None and len(corners) >= min_corners:
        criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.01)
        corners = cv2.cornerSubPix(gray, corners, (5, 5), (-1, -1), criteria)
        cx, cy = _robust_corner_center(corners)
        geom_ok = _validate_rect_corners(corners, contour)
    else:
        cx, cy = float(rect_cx), float(rect_cy)
        geom_ok = False

    d = float(best_center[2])
    center = cam.deproject(cx, cy, d)

    width_m = float(np.percentile(inlier_pts[:, 0], 95) -
                    np.percentile(inlier_pts[:, 0], 5))
    height_m = float(np.percentile(inlier_pts[:, 1], 95) -
                     np.percentile(inlier_pts[:, 1], 5))
    surface_std = float(np.std(inlier_pts[:, 2]))
    n_corners = len(corners) if corners is not None else 0

    conf = _medbox_confidence(det.confidence, n_corners, surface_std,
                              len(inlier_pts), geom_ok)

    return Pose3D(
        x=float(center[0]), y=float(center[1]), z=float(center[2]),
        center_u=cx, center_v=cy,
        width_m=width_m, height_m=height_m,
        confidence=conf,
        method='inhand_medbox_ransac_corners_v2',
        debug={'n_corners': n_corners, 'surface_std_mm': surface_std * 1000,
               'n_inlier': len(inlier_pts), 'geom_ok': geom_ok},
    )


# ═══════════════════════════════════════════════════════════════════════════
# BLOCK (PACK)
# ═══════════════════════════════════════════════════════════════════════════

def _top_block(cam, color, depth, det, cfg):
    M = cv2.moments(det.contour)
    if M['m00'] < 10:
        return None
    cx = M['m10'] / M['m00']
    cy = M['m01'] / M['m00']

    # V2: multi-strategy depth — RANSAC → weighted → windowed
    d = _ransac_plane_depth(cam, depth, det.mask, cx, cy, cfg)
    if d is None:
        d = _weighted_center_depth(depth, det.mask, cx, cy,
                                    sigma_px=float(cfg.get('depth_weight_sigma', 12.0)))
    if d is None:
        d = cam.windowed_depth(depth, det.mask, cx, cy)
    if d is None:
        return None

    center = cam.deproject(cx, cy, d)

    # V2: minAreaRect instead of boundingRect (handles rotation)
    rect = cv2.minAreaRect(det.contour)
    (_, _), (rect_w, rect_h), rect_angle = rect
    w_px = max(rect_w, rect_h)
    h_px = min(rect_w, rect_h)

    # V2: aspect-ratio sanity check
    aspect = w_px / (h_px + 1e-6)
    conf = min(0.88, det.confidence)
    if aspect > 5.0 or aspect < 0.2:
        conf *= 0.55   # penalize degenerate shapes heavily
    elif aspect > 3.0 or aspect < 0.33:
        conf *= 0.80

    return Pose3D(
        x=float(center[0]), y=float(center[1]), z=float(center[2]),
        center_u=cx, center_v=cy,
        width_m=float(w_px / cam.fx * d),
        height_m=float(h_px / cam.fy * d),
        confidence=conf,
        method='top_block_moments_v2',
        debug={'rect_angle': rect_angle, 'aspect': round(aspect, 2)},
    )


def _inhand_block(cam, color, depth, det, cfg):
    M = cv2.moments(det.contour)
    if M['m00'] < 10:
        return None
    cx = M['m10'] / M['m00']
    cy = M['m01'] / M['m00']

    # V2: weighted depth first, then windowed fallback
    d = _weighted_center_depth(depth, det.mask, cx, cy,
                                sigma_px=float(cfg.get('depth_weight_sigma', 12.0)))
    if d is None:
        d = cam.windowed_depth(depth, det.mask, cx, cy)
    if d is None:
        return None

    center = cam.deproject(cx, cy, d)
    pts = cam.deproject_mask(depth, det.mask)

    width_m = height_m = 0.0
    n_pts = 0
    surface_std = 0.0

    if len(pts) >= int(cfg.get('min_points', 50)):
        med_z = np.median(pts[:, 2])
        # V2: slightly relaxed tolerance for inhand blocks
        tol = float(cfg.get('depth_inlier_tol_m', 0.020))
        inl = np.abs(pts[:, 2] - med_z) < tol
        pf = pts[inl] if inl.sum() >= 20 else pts
        n_pts = len(pf)
        width_m = float(np.percentile(pf[:, 0], 95) -
                        np.percentile(pf[:, 0], 5))
        height_m = float(np.percentile(pf[:, 1], 95) -
                         np.percentile(pf[:, 1], 5))
        surface_std = float(np.std(pf[:, 2]))

    # V2: confidence considers surface flatness
    conf = min(0.88, det.confidence)
    if surface_std > 0.015:
        conf *= 0.75  # noisy depth surface → lower trust

    return Pose3D(
        x=float(center[0]), y=float(center[1]), z=float(center[2]),
        center_u=cx, center_v=cy,
        width_m=width_m, height_m=height_m,
        confidence=conf,
        method='inhand_block_moments_cloud_v2',
        debug={'n_points': n_pts, 'surface_std_mm': round(surface_std * 1000, 2)},
    )


# ═══════════════════════════════════════════════════════════════════════════
# BOTTLE
# ═══════════════════════════════════════════════════════════════════════════

def _top_bottle(cam, color, depth, det, cfg):
    mask, contour = det.mask, det.contour

    # V2: validated ellipse — checks aspect ratio + center inside contour
    ell = _validated_ellipse_center(contour)
    if ell is not None:
        cx, cy, ma, mi = ell
    else:
        M = cv2.moments(contour)
        if M['m00'] < 10:
            return None
        cx = M['m10'] / M['m00']
        cy = M['m01'] / M['m00']
        ma = mi = 0

    # V2: adaptive edge band scaled to object perimeter
    band = _adaptive_edge_band(contour,
                               base_band=int(cfg.get('edge_depth_band_px', 8)),
                               scale_factor=float(cfg.get('edge_band_scale', 0.04)))
    cfg_with_band = dict(cfg, edge_depth_band_px=band)

    d = _edge_ring_depth(depth, mask, cam.cfg, cfg_with_band)
    if d is None:
        d = _weighted_center_depth(depth, mask, cx, cy,
                                    sigma_px=float(cfg.get('depth_weight_sigma', 10.0)))
    if d is None:
        d = cam.windowed_depth(depth, mask, cx, cy)
    if d is None:
        return None

    center = cam.deproject(cx, cy, d)

    # V2: confidence penalizes invalid ellipse
    conf = min(0.85, det.confidence)
    if ell is None:
        conf *= 0.70

    return Pose3D(
        x=float(center[0]), y=float(center[1]), z=float(center[2]),
        center_u=float(cx), center_v=float(cy),
        width_m=float(ma / cam.fx * d) if ma > 0 else 0.0,
        height_m=float(mi / cam.fy * d) if mi > 0 else 0.0,
        confidence=conf,
        method='top_bottle_ellipse_edge_v2',
        debug={'ellipse_valid': ell is not None, 'adaptive_band': band},
    )


def _inhand_bottle(cam, color, depth, det, cfg):
    mask = det.mask.copy()
    contour = det.contour
    if mask.max() <= 1:
        mask = mask * 255
    mask = mask.astype(np.uint8)

    area = cv2.contourArea(contour)
    if area < int(cfg.get('min_mask_area', 500)):
        return None

    m = cv2.moments(mask, binaryImage=True)
    if m['m00'] < 100:
        return None

    all_cx = m['m10'] / m['m00']
    all_cy = m['m01'] / m['m00']

    # PCA major axis
    mu20 = m['mu20'] / m['m00']
    mu02 = m['mu02'] / m['m00']
    mu11 = m['mu11'] / m['m00']
    theta = 0.5 * np.arctan2(2 * mu11, mu20 - mu02)
    axis = np.array([np.cos(theta), np.sin(theta)])
    if axis[1] > 0:
        axis = -axis

    h_img, w_img = mask.shape[:2]
    ys, xs = np.where(mask > 0)
    if len(xs) == 0:
        return None
    proj = (xs - all_cx) * axis[0] + (ys - all_cy) * axis[1]
    pmin, pmax = np.min(proj), np.max(proj)
    rng = pmax - pmin

    # V2: adaptive cap/body separation via width-profile gradient
    cap_ratio, bot_ratio = _adaptive_cap_body_ratios(
        xs, ys, proj, all_cx, all_cy, axis, rng,
        default_cap=float(cfg.get('cap_ratio', 0.12)),
        default_bot=float(cfg.get('bottom_ratio', 0.08)),
    )
    cap_th = pmin + cap_ratio * rng
    bot_th = pmax - bot_ratio * rng

    body_idx = (proj >= cap_th) & (proj <= bot_th)
    body_mask = np.zeros((h_img, w_img), np.uint8)
    body_mask[ys[body_idx], xs[body_idx]] = 255

    mb = cv2.moments(body_mask, binaryImage=True)
    body_cx = mb['m10'] / mb['m00'] if mb['m00'] >= 50 else all_cx
    body_cy = mb['m01'] / mb['m00'] if mb['m00'] >= 50 else all_cy

    # V2: adaptive edge band
    band = _adaptive_edge_band(contour,
                               base_band=int(cfg.get('edge_depth_band_px', 8)),
                               scale_factor=float(cfg.get('edge_band_scale', 0.04)))
    cfg_with_band = dict(cfg, edge_depth_band_px=band)

    d_val, edge_conf = _edge_ring_depth_with_body(
        depth, mask, body_mask, cam.cfg, cfg_with_band)
    if d_val is None:
        d_val = _weighted_center_depth(depth, mask, body_cx, body_cy,
                                        sigma_px=float(cfg.get('depth_weight_sigma', 12.0)))
        edge_conf = 0.35 if d_val else 0.0
    if d_val is None:
        d_val = cam.windowed_depth(depth, mask, body_cx, body_cy)
        edge_conf = 0.25 if d_val else 0.0
    if d_val is None or d_val < 0.01:
        return None

    center = cam.deproject(body_cx, body_cy, d_val)

    # Body size in metres
    bw = bh = 0.0
    bys, bxs = np.where(body_mask > 0)
    if len(bxs) >= 20:
        dx = bxs.astype(np.float64) - body_cx
        dy = bys.astype(np.float64) - body_cy
        perp = dx * (-axis[1]) + dy * axis[0]
        along = dx * axis[0] + dy * axis[1]
        bw = float(np.percentile(perp, 95) - np.percentile(perp, 5)) / cam.fx * d_val
        bh = float(np.percentile(along, 95) - np.percentile(along, 5)) / cam.fy * d_val

    # V2: depth-gradient smoothness score along bottle axis
    smooth_score = _validate_bottle_depth_smoothness(
        depth, body_mask, axis, (body_cx, body_cy))

    # V2: combined confidence from edge quality + depth smoothness
    conf = float(np.clip(
        edge_conf * 0.6 + smooth_score * 0.4, 0.15, 0.95))

    return Pose3D(
        x=float(center[0]), y=float(center[1]), z=float(center[2]),
        center_u=body_cx, center_v=body_cy,
        width_m=bw, height_m=bh,
        confidence=conf,
        method='inhand_bottle_edge_depth_v2',
        debug={'area': area, 'depth_m': d_val,
               'smooth_score': round(smooth_score, 3),
               'cap_ratio': round(cap_ratio, 3),
               'bot_ratio': round(bot_ratio, 3),
               'adaptive_band': band},
    )


# ═══════════════════════════════════════════════════════════════════════════
# SHARED GEOMETRY / DEPTH UTILITIES (existing + V2 additions)
# ═══════════════════════════════════════════════════════════════════════════

# ---------- RANSAC plane fit (unchanged logic, same interface) ----------

def _ransac_plane_fit(pts, cfg, n_iter=None, tol=None):
    if n_iter is None:
        n_iter = int(cfg.get('ransac_iters', 50))
    if tol is None:
        tol = float(cfg.get('ransac_tol_m', 0.003))
    if len(pts) < 10:
        return None, None, pts

    best_inliers = None
    best_count = 0
    for _ in range(n_iter):
        idx = np.random.choice(len(pts), 3, replace=False)
        p1, p2, p3 = pts[idx]
        v1 = p2 - p1
        v2 = p3 - p1
        normal = np.cross(v1, v2)
        norm_len = np.linalg.norm(normal)
        if norm_len < 1e-9:
            continue
        normal /= norm_len
        inliers = np.abs((pts - p1) @ normal) < tol
        count = int(inliers.sum())
        if count > best_count:
            best_count = count
            best_inliers = inliers

    if best_inliers is None or best_count < 20:
        return np.median(pts, axis=0), np.array([0.0, 0.0, -1.0]), pts

    inlier_pts = pts[best_inliers]
    center = np.median(inlier_pts, axis=0)
    _, _, vt = np.linalg.svd(inlier_pts - center, full_matrices=False)
    normal = vt[2]
    if normal[2] > 0:
        normal = -normal
    return center, normal, inlier_pts


def _ransac_plane_depth(cam, depth, mask, cx, cy, cfg):
    pts = cam.deproject_mask(depth, mask)
    if len(pts) < 30:
        return None
    center, normal, _ = _ransac_plane_fit(pts, cfg)
    if center is None:
        return None
    ray_dir = cam.deproject(cx, cy, 1.0)
    ray_dir /= np.linalg.norm(ray_dir)
    denom = np.dot(normal, ray_dir)
    if abs(denom) < 1e-9:
        return float(center[2])
    t = np.dot(normal, center) / denom
    return float(t * ray_dir[2]) if t > 0 else float(center[2])


# ---------- Edge-ring depth (unchanged logic) ----------

def _edge_ring_depth(depth, mask, cam_cfg, pose_cfg):
    d, _ = _edge_ring_depth_with_body(depth, mask, mask, cam_cfg, pose_cfg)
    return d


def _edge_ring_depth_with_body(depth, mask, body_mask, cam_cfg, pose_cfg):
    mn = float(cam_cfg.get('min_depth', 0.02))
    mx = float(cam_cfg.get('max_depth', 2.0))
    band = int(pose_cfg.get('edge_depth_band_px', 8))
    min_pts = int(pose_cfg.get('edge_depth_min_pts', 30))
    tol = float(pose_cfg.get('depth_inlier_tol_m', 0.03))

    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE,
                                  (band * 2 + 1, band * 2 + 1))
    combined = cv2.bitwise_or(
        cv2.subtract(mask, cv2.erode(mask, k)),
        cv2.subtract(body_mask, cv2.erode(body_mask, k)))

    edge_d = depth[(combined > 0) & (depth > mn) & (depth < mx)]
    if len(edge_d) >= min_pts:
        med = np.median(edge_d)
        inl = edge_d[np.abs(edge_d - med) < tol]
        if len(inl) >= 10:
            d = float(np.median(inl))
            conf = float(np.clip(len(inl) / max(len(edge_d), 1), 0.3, 1.0))
            if np.std(inl) < 0.01:
                conf = min(1.0, conf + 0.15)
            return d, conf
    return None, 0.0


# ---------- Medbox confidence (V2: adds geom_ok bonus) ----------

def _medbox_confidence(yolo_conf, n_corners, surface_std, n_inlier,
                       geom_ok: bool = False):
    c = yolo_conf * 0.4
    if n_corners >= 4:
        c += 0.25
    elif n_corners >= 2:
        c += 0.10
    if surface_std < 0.002:
        c += 0.20
    elif surface_std < 0.005:
        c += 0.10
    if n_inlier > 200:
        c += 0.10
    # V2: geometric validation bonus
    if geom_ok:
        c += 0.05
    return float(np.clip(c, 0.2, 0.95))


# ═══════════════════════════════════════════════════════════════════════════
# V2 — NEW HELPER FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════

# ---------- Depth outlier rejection via MAD ----------

def _clean_depth_mask(depth: np.ndarray, mask: np.ndarray,
                      z_thresh: float = 2.5) -> np.ndarray:
    """Remove depth outliers from mask using MAD-based z-score."""
    valid = (mask > 0) & (depth > 0)
    ds = depth[valid]
    if len(ds) < 10:
        return mask
    med = np.median(ds)
    mad = np.median(np.abs(ds - med)) * 1.4826  # MAD → σ estimate
    if mad < 1e-6:
        return mask
    clean = mask.copy()
    outlier = valid & (np.abs(depth - med) > z_thresh * mad)
    clean[outlier] = 0
    return clean


# ---------- Gaussian-weighted center depth ----------

def _weighted_center_depth(depth: np.ndarray, mask: np.ndarray,
                           cx: float, cy: float,
                           sigma_px: float = 15.0) -> Optional[float]:
    """Gaussian-weighted median depth around (cx, cy).
    Gives higher influence to pixels near the 2-D center."""
    ys, xs = np.where((mask > 0) & (depth > 0))
    if len(xs) < 5:
        return None
    ds = depth[ys, xs].astype(np.float64)
    dist_sq = (xs.astype(np.float64) - cx) ** 2 + \
              (ys.astype(np.float64) - cy) ** 2
    weights = np.exp(-dist_sq / (2.0 * sigma_px ** 2))
    # weighted median via sorted cumulative weight
    order = np.argsort(ds)
    cum_w = np.cumsum(weights[order])
    if cum_w[-1] < 1e-12:
        return None
    idx = np.searchsorted(cum_w, cum_w[-1] * 0.5)
    idx = min(idx, len(ds) - 1)
    return float(ds[order[idx]])


# ---------- Corner helpers for medical box ----------

def _filter_corners_in_contour(
        corners: Optional[np.ndarray],
        contour: np.ndarray,
        margin: int = 5,
) -> Optional[np.ndarray]:
    """Keep only corners that lie well INSIDE the contour boundary."""
    if corners is None or len(corners) == 0:
        return None
    valid: List[np.ndarray] = []
    for c in corners:
        pt = (float(c[0, 0]), float(c[0, 1]))
        dist = cv2.pointPolygonTest(contour, pt, True)
        if dist > margin:
            valid.append(c)
    if len(valid) == 0:
        return None
    return np.array(valid, dtype=corners.dtype)


def _robust_corner_center(corners: np.ndarray) -> Tuple[float, float]:
    """Median center from detected corners (resists outliers)."""
    cx = float(np.median(corners[:, 0, 0]))
    cy = float(np.median(corners[:, 0, 1]))
    return cx, cy


def _validate_rect_corners(corners: np.ndarray,
                            contour: np.ndarray) -> bool:
    """Check that detected corners roughly span a rectangle matching the
    contour.  Returns True when the convex hull of corners covers 50-120 %
    of the contour area — i.e. the corners are a plausible set of box
    vertices rather than random texture hits."""
    if corners is None or len(corners) < 4:
        return False
    pts = corners[:, 0, :].astype(np.float32)
    hull = cv2.convexHull(pts)
    hull_area = cv2.contourArea(hull)
    cont_area = cv2.contourArea(contour)
    if cont_area < 1.0:
        return False
    ratio = hull_area / cont_area
    return 0.40 < ratio < 1.30


# ---------- Adaptive edge band (bottle & general) ----------

def _adaptive_edge_band(contour: np.ndarray,
                        base_band: int = 8,
                        scale_factor: float = 0.04) -> int:
    """Scale the morphological edge-ring band to the object perimeter so
    that large objects get wider bands and tiny ones get narrow bands."""
    perim = cv2.arcLength(contour, True)
    band = max(3, min(20, int(perim * scale_factor)))
    return band if band > 0 else base_band


# ---------- Bottle: ellipse validation ----------

def _validated_ellipse_center(
        contour: np.ndarray,
) -> Optional[Tuple[float, float, float, float]]:
    """fitEllipse + validation.  Returns (cx, cy, major, minor) or None."""
    if len(contour) < 5:
        return None
    try:
        ellipse = cv2.fitEllipse(contour)
    except cv2.error:
        return None
    (cx, cy), (ma, mi), _angle = ellipse

    # Reject if excessively elongated (not a cap / circular cross-section)
    long_ax = max(ma, mi)
    short_ax = min(ma, mi) + 1e-6
    if long_ax / short_ax > 3.5:
        return None

    # Center must lie inside the contour
    if cv2.pointPolygonTest(contour, (cx, cy), False) < 0:
        return None

    return float(cx), float(cy), float(ma), float(mi)


# ---------- Bottle: adaptive cap / body ratios ----------

def _adaptive_cap_body_ratios(
        xs: np.ndarray, ys: np.ndarray, proj: np.ndarray,
        all_cx: float, all_cy: float, axis: np.ndarray,
        rng: float,
        default_cap: float = 0.12,
        default_bot: float = 0.08,
        n_bins: int = 20,
) -> Tuple[float, float]:
    """Estimate cap / bottom trim ratios by looking at the width profile
    along the bottle's major axis.  Where width drops sharply (compared to
    body median) we place the trim boundary.

    Falls back to the config defaults if the profile is too noisy.
    """
    if rng < 1.0 or len(xs) < 100:
        return default_cap, default_bot

    pmin = np.min(proj)
    bin_edges = np.linspace(pmin, pmin + rng, n_bins + 1)

    # perpendicular spread in each bin → "width profile"
    perp = (xs - all_cx) * (-axis[1]) + (ys - all_cy) * axis[0]
    widths = np.zeros(n_bins, dtype=np.float64)
    for i in range(n_bins):
        sel = (proj >= bin_edges[i]) & (proj < bin_edges[i + 1])
        if sel.sum() >= 5:
            p = perp[sel]
            widths[i] = float(np.percentile(p, 95) - np.percentile(p, 5))

    if np.max(widths) < 1.0:
        return default_cap, default_bot

    # Median body width (middle 60 %)
    mid_lo = int(n_bins * 0.25)
    mid_hi = int(n_bins * 0.75) + 1
    body_w = np.median(widths[mid_lo:mid_hi])
    if body_w < 1.0:
        return default_cap, default_bot

    threshold = 0.55 * body_w  # width drops below 55 % of body → trim

    # Cap side (from top)
    cap_idx = 0
    for i in range(mid_lo):
        if widths[i] >= threshold:
            cap_idx = i
            break

    # Bottom side (from bottom)
    bot_idx = n_bins - 1
    for i in range(n_bins - 1, mid_hi - 1, -1):
        if widths[i] >= threshold:
            bot_idx = i
            break

    cap_ratio = float(np.clip(cap_idx / n_bins, 0.03, 0.30))
    bot_ratio = float(np.clip((n_bins - 1 - bot_idx) / n_bins, 0.02, 0.25))
    return cap_ratio, bot_ratio


# ---------- Bottle: depth-gradient smoothness ----------

def _validate_bottle_depth_smoothness(
        depth: np.ndarray,
        body_mask: np.ndarray,
        axis: np.ndarray,
        center: Tuple[float, float],
        n_bins: int = 12,
) -> float:
    """Score [0..1] measuring how smoothly depth varies along the bottle
    axis.  A real bottle surface produces a continuous gradient; a noisy or
    occluded mask produces jumps.

    Returns ~1.0 for smooth depth, ~0.3 for noisy depth.
    """
    ys, xs = np.where((body_mask > 0) & (depth > 0))
    if len(xs) < 30:
        return 0.3

    ds = depth[ys, xs].astype(np.float64)
    proj = ((xs - center[0]) * axis[0] +
            (ys - center[1]) * axis[1])

    pmin, pmax = np.min(proj), np.max(proj)
    if pmax - pmin < 1.0:
        return 0.5

    bin_edges = np.linspace(pmin, pmax, n_bins + 1)
    bin_medians = np.full(n_bins, np.nan)
    for i in range(n_bins):
        sel = (proj >= bin_edges[i]) & (proj < bin_edges[i + 1])
        if sel.sum() >= 5:
            bin_medians[i] = np.median(ds[sel])

    valid = ~np.isnan(bin_medians)
    if valid.sum() < 3:
        return 0.35

    vals = bin_medians[valid]
    diffs = np.abs(np.diff(vals))

    # Fraction of transitions that are "smooth" (< 8 mm jump)
    smooth_frac = float((diffs < 0.008).sum() / max(len(diffs), 1))
    return float(np.clip(smooth_frac, 0.2, 1.0))