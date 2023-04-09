from torchvision.datasets import ImageFolder


def image_dataset(root, transform=None):
    return ImageFolder(root=root, transform=transform)
