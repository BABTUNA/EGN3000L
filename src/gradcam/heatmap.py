import torch


def gradcam_heatmap(activations, gradients):
    weights = gradients.mean(dim=(2, 3), keepdim=True)
    heatmap = (weights * activations).sum(dim=1)
    heatmap = torch.relu(heatmap)
    maximum = heatmap.flatten(1).max(dim=1).values.reshape(-1, 1, 1)
    return heatmap / maximum.clamp_min(1e-8)
