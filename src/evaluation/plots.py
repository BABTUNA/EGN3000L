import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay


def plot_confusion(matrix, class_names, output):
    figure, axis = plt.subplots(figsize=(8, 8))
    ConfusionMatrixDisplay(matrix, display_labels=class_names).plot(
        ax=axis,
        cmap="Blues",
        colorbar=False,
    )
    figure.tight_layout()
    figure.savefig(output, dpi=150)
    plt.close(figure)
