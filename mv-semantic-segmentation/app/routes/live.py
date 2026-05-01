"""Streaming route to serve live segmentation overlays from webcam."""
from flask import Blueprint, current_app, Response
from PIL import Image
import cv2
from io import BytesIO
import numpy as np

bp = Blueprint("live", __name__)

@bp.route("/video_feed")
def video_feed():
    return Response(_frame_generator(), mimetype="multipart/x-mixed-replace; boundary=frame")

def _frame_generator():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        cap.open(0)
    seg_model = current_app.config.get("SEG_MODEL", None)  # type: ignore
    if seg_model is None:
        cap.release()
        return
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        # Convert to PIL for segmentation model input
        image_pil = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        class_map = seg_model.forward(image_pil)
        color_map = seg_model.color_mask(class_map)
        color_bgr = cv2.cvtColor(color_map, cv2.COLOR_RGB2BGR)
        overlay = cv2.addWeighted(frame, 0.7, color_bgr, 0.3, 0)
        ret2, buf = cv2.imencode('.jpg', overlay)
        if not ret2:
            continue
        frame_bytes = buf.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
    cap.release()
