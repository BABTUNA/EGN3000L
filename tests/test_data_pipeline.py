from PIL import Image

from src.data.transforms import evaluation_transform


def test_evaluation_transform_returns_expected_shape():
    image = Image.new("RGB", (300, 180))
    tensor = evaluation_transform(224)(image)
    assert tensor.shape == (3, 224, 224)
