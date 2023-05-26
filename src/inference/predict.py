import json

import torch


def load_labels(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def predict_topk(model, image_tensor, labels, device="cpu", k=3):
    model.eval()
    with torch.inference_mode():
        probabilities = torch.softmax(model(image_tensor.to(device)), dim=1)
        scores, indices = probabilities.topk(k, dim=1)
    return [(labels[str(index)], score) for index, score in zip(indices[0].tolist(), scores[0].tolist())]
