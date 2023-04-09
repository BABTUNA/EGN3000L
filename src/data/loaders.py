from torch.utils.data import DataLoader


def make_loader(dataset, batch_size=32, training=False):
    return DataLoader(
        dataset,
        batch_size=batch_size,
        shuffle=training,
        num_workers=2,
        pin_memory=True,
    )
