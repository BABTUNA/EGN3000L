import random
import shutil
from pathlib import Path


def split_class(source, destination, train_fraction=0.7, validation_fraction=0.15, seed=42):
    files = sorted(Path(source).glob("*"))
    random.Random(seed).shuffle(files)
    train_end = round(len(files) * train_fraction)
    validation_end = train_end + round(len(files) * validation_fraction)
    for split, items in zip(("train", "validation", "test"), (files[:train_end], files[train_end:validation_end], files[validation_end:])):
        target = Path(destination, split, Path(source).name)
        target.mkdir(parents=True, exist_ok=True)
        for item in items:
            shutil.copy2(item, target / item.name)
