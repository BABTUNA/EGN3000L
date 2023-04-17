def update_totals(logits, targets, loss, totals):
    batch_size = len(targets)
    totals["examples"] += batch_size
    totals["loss"] += loss.item() * batch_size
    totals["correct"] += (logits.argmax(1) == targets).sum().item()


def summarize(totals):
    count = max(totals["examples"], 1)
    return {"loss": totals["loss"] / count, "accuracy": totals["correct"] / count}
