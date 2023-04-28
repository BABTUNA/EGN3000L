from torch.optim.lr_scheduler import ReduceLROnPlateau


def validation_scheduler(optimizer):
    return ReduceLROnPlateau(
        optimizer,
        mode="min",
        factor=0.5,
        patience=2,
        min_lr=1e-6,
    )
