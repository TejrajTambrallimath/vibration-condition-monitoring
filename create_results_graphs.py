import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.metrics import ConfusionMatrixDisplay

RESULTS = Path("results")
RESULTS.mkdir(exist_ok=True)

# Graph 1: Model comparison
df = pd.read_csv(RESULTS / "model_comparison.csv")

plt.figure(figsize=(8, 5))
plt.bar(df["Model"], df["Accuracy"])
plt.ylim(0, 1.05)
plt.ylabel("Accuracy")
plt.xlabel("Machine Learning Model")
plt.title("Model Accuracy Comparison")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(RESULTS / "model_accuracy_comparison.png", dpi=300)
plt.close()

# Graph 2: Independent-test confusion matrix
predictions = pd.read_csv(
    RESULTS / "independent_test_predictions.csv"
)

display = ConfusionMatrixDisplay.from_predictions(
    predictions["actual"],
    predictions["predicted"],
    labels=["NORMAL", "ABNORMAL"],
    display_labels=["NORMAL", "ABNORMAL"],
    cmap="Blues",
    values_format="d"
)

display.ax_.set_title(
    "Independent Test Confusion Matrix\n(118 windows from 2 recordings)"
)
display.figure_.tight_layout()
display.figure_.savefig(
    RESULTS / "independent_test_confusion_matrix.png",
    dpi=300
)
plt.close(display.figure_)

print("Graphs created successfully:")
print(RESULTS / "model_accuracy_comparison.png")
print(RESULTS / "independent_test_confusion_matrix.png")
