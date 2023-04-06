import json
from pathlib import Path


def save_class_map(classes, path):
    mapping = {str(index): name for index, name in enumerate(classes)}
    Path(path).write_text(json.dumps(mapping, indent=2))


def load_class_map(path):
    return json.loads(Path(path).read_text())
