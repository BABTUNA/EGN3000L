from src.training.metrics import summarize, update_totals


def train_epoch(model, loader, loss_fn, optimizer, device):
    model.train()
    totals = {"examples": 0, "loss": 0.0, "correct": 0}
    for images, targets in loader:
        images, targets = images.to(device), targets.to(device)
        optimizer.zero_grad()
        logits = model(images)
        loss = loss_fn(logits, targets)
        loss.backward()
        optimizer.step()
        update_totals(logits, targets, loss, totals)
    return summarize(totals)
