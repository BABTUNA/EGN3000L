from collections import Counter
from pathlib import Path


def count_images(root):
    counts = Counter()
    for class_dir in Path(root).iterdir():
        if class_dir.is_dir():
            counts[class_dir.name] = sum(path.is_file() for path in class_dir.iterdir())
    return counts


if __name__ == "__main__":
    print(count_images("data/splits/train"))
