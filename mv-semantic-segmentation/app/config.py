import os

# Simple dynamic config holder for the app
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
MODEL_NAME = "deeplabv3_resnet50"
DEVICE = "cpu"  # can be overridden to 'cuda' if CUDA is available
