"""UI routes for the MV project (image upload results)."""
from flask import Blueprint, request, jsonify, render_template
from PIL import Image
import numpy as np

bp = Blueprint("main", __name__)

# Import locally to avoid import cycles at module load time; the app factory
# will inject a SegmentationModel instance into app.config.
from ..models.segmentation import SegmentationModel  # type: ignore
from flask import current_app

@bp.route("/")
def index():
    return render_template("index.html")

@bp.route("/upload", methods=["POST"])
def upload():
    if "image" not in request.files:
        return jsonify({"error": "No image file provided"}), 400

    file = request.files["image"]
    image_pil = Image.open(file).convert("RGB")

    # Retrieve shared segmentation model from app context
    seg_model: SegmentationModel = current_app.config.get("SEG_MODEL")  # type: ignore
    if seg_model is None:
        return jsonify({"error": "Segmentation model not initialized"}), 500

    class_map = seg_model.forward(image_pil)
    color_map = seg_model.color_mask(class_map)

    # Overlay: blend original and color map (RGB)
    orig_np = np.asarray(image_pil).astype(np.float32)
    color_np = color_map.astype(np.float32)
    overlay = (0.7 * orig_np + 0.3 * color_np).clip(0, 255).astype(np.uint8)

    # Convert to PNG in-memory and base64-encode for transport in JSON
    from PIL import Image as PILImage
    from io import BytesIO
    import base64

    overlay_pil = PILImage.fromarray(overlay, mode="RGB")
    buf = BytesIO()
    overlay_pil.save(buf, format="PNG")
    data = buf.getvalue()
    data_b64 = base64.b64encode(data).decode("ascii")
    return jsonify({"overlay": data_b64})
