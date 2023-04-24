from torch import nn
from torchvision.models import ResNet18_Weights, resnet18


def transfer_model(classes, pretrained=True):
    weights = ResNet18_Weights.DEFAULT if pretrained else None
    model = resnet18(weights=weights)
    model.fc = nn.Linear(model.fc.in_features, classes)
    return model
