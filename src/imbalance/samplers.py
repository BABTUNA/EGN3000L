import torch
from torch.utils.data import WeightedRandomSampler

from src.imbalance.counts import inverse_frequency_weights


def balanced_sampler(dataset):
    class_weights = inverse_frequency_weights(dataset)
    sample_weights = torch.tensor([class_weights[target] for target in dataset.targets])
    return WeightedRandomSampler(sample_weights, len(sample_weights), replacement=True)
