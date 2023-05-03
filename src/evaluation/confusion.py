from sklearn.metrics import confusion_matrix


def build_confusion_matrix(targets, predictions, labels):
    return confusion_matrix(targets, predictions, labels=labels)
