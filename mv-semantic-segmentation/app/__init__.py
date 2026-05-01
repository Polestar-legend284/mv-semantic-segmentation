"""Flask app factory for the MV project."""

from flask import Flask

from .routes.main import bp as main_bp
from .routes.live import bp as live_bp
from .models.segmentation import SegmentationModel


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "mvsecret-key"

    # Shared segmentation model (CPU/GPU auto-detect)
    app.config["SEG_MODEL"] = SegmentationModel()

    # Register blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(live_bp)
    return app
