import torch

from src.training.metrics import summarize, update_totals


def validate(model, loader, loss_fn, device):
    model.eval()
    totals = {"examples": 0, "loss": 0.0, "correct": 0}
    with torch.inference_mode():
        for images, targets in loader:
            images, targets = images.to(device), targets.to(device)
            logits = model(images)
            loss = loss_fn(logits, targets)
            update_totals(logits, targets, loss, totals)
    return summarize(totals)
