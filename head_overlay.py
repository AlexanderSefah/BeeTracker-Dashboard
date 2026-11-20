"""Display the trained head point as a small yellow box."""
from math import isfinite

import cv2


def draw_head_boxes(frame, result):
    keypoints = result.keypoints
    if keypoints is None or keypoints.conf is None:
        return
    height, width = frame.shape[:2]
    for x, y, confidence in keypoints.data[:, 0, :].cpu().tolist():
        if not all(isfinite(value) for value in (x, y, confidence)) or confidence < 0.5:
            continue
        if not (0 <= x < width and 0 <= y < height):
            continue
        x, y = round(x), round(y)
        # One keypoint gives a center, not a head's actual bounding-box size.
        cv2.rectangle(frame, (max(0, x - 6), max(0, y - 6)),
                      (min(width - 1, x + 6), min(height - 1, y + 6)), (0, 255, 255), 1)
