import torch
from torch import nn

from src.imbalance.counts import inverse_frequency_weights


def weighted_cross_entropy(dataset, device="cpu"):
    weights = torch.tensor(inverse_frequency_weights(dataset), dtype=torch.float32, device=device)
    return nn.CrossEntropyLoss(weight=weights)
