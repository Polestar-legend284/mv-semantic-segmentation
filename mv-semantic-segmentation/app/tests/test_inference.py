import numpy as np
from PIL import Image
import torch

# Import the segmentation wrapper
import sys
sys.path.insert(0, 'mv_vision')
from mv_vision.app.models.segmentation import SegmentationModel


def test_forward_runs_on_dummy_image():
    model = SegmentationModel()
    # Create a small dummy RGB image (224x224)
    arr = (np.random.rand(224, 224, 3) * 255).astype('uint8')
    img = Image.fromarray(arr, 'RGB')
    class_map = model.forward(img)
    assert class_map.shape == (224, 224)
    assert class_map.dtype == np.uint8
