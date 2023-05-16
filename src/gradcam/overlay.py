import numpy as np
from PIL import Image


def overlay_heatmap(image, heatmap, strength=0.4):
    base = np.asarray(image.convert("RGB"), dtype=np.float32)
    mask = np.asarray(Image.fromarray((heatmap * 255).astype("uint8")).resize(image.size))
    color = np.zeros_like(base)
    color[..., 0] = mask
    blended = base * (1 - strength) + color * strength
    return Image.fromarray(blended.clip(0, 255).astype("uint8"))
