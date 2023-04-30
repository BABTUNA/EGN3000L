from collections import Counter


def class_counts(dataset):
    return Counter(dataset.targets)


def inverse_frequency_weights(dataset):
    counts = class_counts(dataset)
    total = sum(counts.values())
    return [total / counts[index] for index in range(len(dataset.classes))]
