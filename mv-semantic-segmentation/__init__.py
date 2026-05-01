"""mv_vision package initializer.

This module exposes a tiny entrypoint to create the Flask app for the MV
project. It wires up the routes and a shared segmentation model instance so
that the UI can upload static images and stream live video with semantic
segmentation overlays.
"""

from .app import create_app

__all__ = ["create_app"]
