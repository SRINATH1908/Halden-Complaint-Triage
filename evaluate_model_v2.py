
import pandas as pd

# Load V2 predictions
df = pd.read_csv("llm_predictions_v2.csv")

# Remove failed predictions, if any
df = df.dropna(subset=["predicted_desk", "actual_desk"])

labels = sorted(df["actual_desk"].unique())

# Confusion matrix
cm = pd.crosstab(
    df["actual_desk"],
    df["predicted_desk"],
    rownames=["Actual"],
    colnames=["Predicted"],
    dropna=False
).reindex(index=labels, columns=labels, fill_value=0)

# Calculate class-level metrics
results = []

for label in labels:
    tp = cm.loc[label, label]
    fp = cm[label].sum() - tp
    fn = cm.loc[label].sum() - tp

    precision = tp / (tp + fp) if (tp + fp) else 0
    recall = tp / (tp + fn) if (tp + fn) else 0
    f1 = (
        2 * precision * recall / (precision + recall)
        if (precision + recall) else 0
    )

    results.append({
        "desk": label,
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1, 4)
    })

metrics = pd.DataFrame(results)

accuracy = (df["predicted_desk"] == df["actual_desk"]).mean()

print("\n--- V2 MODEL EVALUATION ---")
print("Total evaluated:", len(df))
print("Correct predictions:", (df["predicted_desk"] == df["actual_desk"]).sum())
print("Accuracy:", round(accuracy * 100, 2), "%")
print("Macro Precision:", round(metrics["precision"].mean(), 4))
print("Macro Recall:", round(metrics["recall"].mean(), 4))
print("Macro F1:", round(metrics["f1_score"].mean(), 4))

print("\n--- CLASS-WISE METRICS ---")
print(metrics.to_string(index=False))

print("\n--- CONFUSION MATRIX ---")
print(cm)

metrics.to_csv("model_metrics_v2.csv", index=False)
cm.to_csv("confusion_matrix_v2.csv")

print("\nV2 evaluation files saved successfully.")
