"""Semantic segmentation model wrapper (pretrained DeepLabV3 on COCO)."""
from typing import Optional
import torch
from torchvision import models, transforms
from PIL import Image
import numpy as np


class SegmentationModel:
    """Simple semantic segmentation wrapper using torchvision models."""

    def __init__(self, device: Optional[str] = None):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        # Use a ready-made semantic segmentation model
        self.model = models.segmentation.deeplabv3_resnet50(pretrained=True)
        self.model = self.model.to(self.device)
        self.model.eval()

        self.preprocess = transforms.Compose(
            [transforms.ToTensor(),
             transforms.Normalize(mean=[0.485, 0.456, 0.406],
                                  std=[0.229, 0.224, 0.225])]
        )

        # Simple 21-class palette for PASCAL VOC (we'll generate a distinct color per class)
        self.palette = [(int((i * 37) % 255), int((i * 17) % 255), int((i * 97) % 255)) for i in range(21)]

    def _to_pil(self, image_pil: Image.Image) -> Image.Image:
        return image_pil.convert("RGB")

    def forward(self, image_pil: Image.Image) -> np.ndarray:
        """Run a forward pass. Returns a HxW array of class ids (0..20)."""
        img = self._to_pil(image_pil)
        input_tensor = self.preprocess(img).unsqueeze(0).to(self.device)
        with torch.no_grad():
            output = self.model(input_tensor)["out"].cpu()[0]  # shape: C x H x W
        # Softmax across class dimension to get probabilities, then argmax per pixel
        probs = torch.softmax(output, dim=0)
        class_map = torch.argmax(probs, dim=0).numpy().astype(np.uint8)
        return class_map  # HxW, values in 0..20

    def color_mask(self, class_map: np.ndarray) -> np.ndarray:
        """Convert a class map to an RGB color mask."""
        h, w = class_map.shape
        mask = np.zeros((h, w, 3), dtype=np.uint8)
        for cls_id, color in enumerate(self.palette):
            mask[class_map == cls_id] = color
        return mask
