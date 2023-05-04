from sklearn.metrics import classification_report


def per_class_report(targets, predictions, class_names):
    return classification_report(
        targets,
        predictions,
        target_names=class_names,
        output_dict=True,
        zero_division=0,
    )
