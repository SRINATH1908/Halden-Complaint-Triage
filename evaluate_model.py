import pandas as pd
import matplotlib.pyplot as plt

# Load prediction results
df = pd.read_csv("llm_predictions.csv")

DESKS = [
    "Credit reporting",
    "Debt collection",
    "Cards",
    "Bank and transfers",
    "Mortgage",
    "Student loan",
    "Vehicle loan",
    "Other lending"
]

# Remove API errors from performance calculations
valid = df[df["predicted_desk"] != "ERROR"].copy()

y_true = valid["actual_desk"]
y_pred = valid["predicted_desk"]

print("\n" + "=" * 45)
print("HALDEN MODEL PERFORMANCE EVALUATION")
print("=" * 45)

print("Total complaints:", len(df))
print("Successful predictions:", len(valid))
print("API errors:", len(df) - len(valid))

# Calculate confusion matrix
cm = pd.DataFrame(
    0,
    index=DESKS,
    columns=DESKS
)

for actual, predicted in zip(y_true, y_pred):
    cm.loc[actual, predicted] += 1

# Calculate metrics
results = []

for desk in DESKS:

    TP = cm.loc[desk, desk]

    FP = cm[desk].sum() - TP
    FN = cm.loc[desk].sum() - TP

    precision = TP / (TP + FP) if TP + FP else 0
    recall = TP / (TP + FN) if TP + FN else 0

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    results.append({
        "Desk": desk,
        "Precision": precision,
        "Recall": recall,
        "F1 Score": f1,
        "Support": cm.loc[desk].sum()
    })

metrics = pd.DataFrame(results)

# Overall accuracy
accuracy = (y_true == y_pred).mean()

# Macro F1
macro_f1 = metrics["F1 Score"].mean()

print(f"\nAccuracy: {accuracy * 100:.2f}%")
print(f"Macro F1 Score: {macro_f1:.4f}")

print("\nDESK-WISE PERFORMANCE")
print(metrics.to_string(index=False, formatters={
    "Precision": "{:.3f}".format,
    "Recall": "{:.3f}".format,
    "F1 Score": "{:.3f}".format
}))

print("\nCONFUSION MATRIX")
print(cm)

# Save metrics
metrics.to_csv("model_metrics.csv", index=False)
cm.to_csv("confusion_matrix.csv")

# Visualise confusion matrix
fig, ax = plt.subplots(figsize=(12, 9))

im = ax.imshow(cm.values, cmap="Blues")

ax.set_xticks(range(len(DESKS)))
ax.set_yticks(range(len(DESKS)))

ax.set_xticklabels(DESKS, rotation=45, ha="right")
ax.set_yticklabels(DESKS)

ax.set_xlabel("Predicted Desk")
ax.set_ylabel("Actual Desk")
ax.set_title("Halden Complaint Triage - Confusion Matrix")

for i in range(len(DESKS)):
    for j in range(len(DESKS)):
        ax.text(
            j, i, cm.iloc[i, j],
            ha="center",
            va="center"
        )

fig.colorbar(im)
plt.tight_layout()

plt.savefig("confusion_matrix.png", dpi=300)
plt.show()

print("\n" + "=" * 45)
print("EVALUATION COMPLETED")
print("=" * 45)

print("Files generated:")
print("1. model_metrics.csv")
print("2. confusion_matrix.csv")
print("3. confusion_matrix.png")
