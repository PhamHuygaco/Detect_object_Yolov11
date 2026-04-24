"""
YOLO instance-segmentation detector.

Produces a list of Detection objects, each with optional mask + contour.
"""
from __future__ import annotations

import logging

import cv2
import numpy as np
from dataclasses import dataclass
from typing import List, Optional, Tuple

logger = logging.getLogger(__name__)


def normalize_label(s: str) -> str:
    """'Medical-Box' → 'medical_box'"""
    return str(s).strip().lower().replace(' ', '_').replace('-', '_')


@dataclass
class Detection:
    raw_label: str
    norm_label: str
    object_type: str          # e.g. MEDICAL_BOX, BLOCK, BOTTLE
    confidence: float
    bbox: Tuple[int, int, int, int]   # x1, y1, x2, y2
    center_px: Tuple[float, float]
    mask: Optional[np.ndarray] = None       # uint8 0/255
    contour: Optional[np.ndarray] = None    # largest external contour


class YoloDetector:

    def __init__(self, cfg: dict, label_routing: dict):
        from ultralytics import YOLO    # lazy — avoid import at module level
        self._model = YOLO(cfg['model_path'])
        self._conf = float(cfg.get('conf_threshold', 0.25))
        self._iou = float(cfg.get('iou_threshold', 0.50))
        self._imgsz = int(cfg.get('imgsz', 640))
        self._routing = {
            normalize_label(k): v for k, v in label_routing.items()
        }
        names = getattr(self._model.model, 'names', {})
        logger.info(f"Loaded {cfg['model_path']} classes={names}")

    def detect(self, frame: np.ndarray) -> List[Detection]:
        results = self._model.predict(
            frame, conf=self._conf, iou=self._iou,
            imgsz=self._imgsz, verbose=False, retina_masks=True)

        out: List[Detection] = []
        for r in results:
            if getattr(r, 'boxes', None) is None:
                continue

            names = r.names
            has_masks = getattr(r, 'masks', None) is not None

            for i in range(len(r.boxes)):
                cls_id = int(r.boxes.cls[i].item())
                conf = float(r.boxes.conf[i].item())
                raw = str(names[cls_id]).strip().lower()
                norm = normalize_label(raw)
                obj_type = self._routing.get(norm, 'BLOCK')

                x1, y1, x2, y2 = (
                    r.boxes.xyxy[i].cpu().numpy().astype(int))
                cx = (x1 + x2) / 2.0
                cy = (y1 + y2) / 2.0

                mask, contour = self._extract_mask(
                    r, i, frame.shape[:2], has_masks)

                # Refine center + bbox from mask contour (more accurate
                # than box center when mask is available)
                if contour is not None:
                    M = cv2.moments(contour)
                    if M['m00'] > 1:
                        cx = M['m10'] / M['m00']
                        cy = M['m01'] / M['m00']
                    bx, by, bw, bh = cv2.boundingRect(contour)
                    x1, y1 = bx, by
                    x2, y2 = bx + bw, by + bh

                out.append(Detection(
                    raw_label=raw, norm_label=norm,
                    object_type=obj_type, confidence=conf,
                    bbox=(x1, y1, x2, y2), center_px=(cx, cy),
                    mask=mask, contour=contour))

        return out

    @staticmethod
    def _extract_mask(
        result, idx: int, frame_hw: Tuple[int, int], has_masks: bool,
    ) -> Tuple[Optional[np.ndarray], Optional[np.ndarray]]:
        """Extract binary mask + largest contour for detection *idx*."""
        if not has_masks or idx >= len(result.masks.data):
            return None, None

        try:
            raw = result.masks.data[idx].cpu().numpy()
            m = (raw > 0.5).astype(np.uint8)

            if m.shape[:2] != frame_hw:
                m = cv2.resize(
                    m, (frame_hw[1], frame_hw[0]),
                    interpolation=cv2.INTER_NEAREST)

            mask = m * 255
            contours, _ = cv2.findContours(
                mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            contour = max(contours, key=cv2.contourArea) if contours else None
            return mask, contour

        except Exception as e:
            logger.warning(f"Mask extraction failed for det {idx}: {e}")
            return None, None
