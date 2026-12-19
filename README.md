# Halden Complaint Triage

## Project Overview
This project develops and evaluates two approaches for routing consumer financial complaints into eight operational desks:

1. Classical Machine Learning – TF-IDF and Logistic Regression.
2. Large Language Model – Gemini API.

The objective is to assess classification performance and identify operational considerations for complaint triage.

## Project Structure

- build_sample.py – Dataset preparation
- make_eval40.py – Evaluation sample preparation
- make_drift.py – Drift-window preparation
- llm_router.py – Gemini complaint classification
- evaluate_model_v2.py – Gemini evaluation
- classical_ml_model.ipynb – Classical ML model training
- classical_ml_predictions.csv – Classical ML predictions
- classical_ml_metrics.csv – Classical ML evaluation metrics
- classical_ml_confusion_matrix.csv – Classical ML confusion matrix
- llm_predictions_v2.csv – Gemini predictions
- model_metrics_v2.csv – Gemini evaluation metrics
- confusion_matrix_v2.csv – Gemini confusion matrix
- llm_task_gate_evidence.md – LLM task-gate evidence
- memo.md – Case study memo
- halden_mlflow_evidence.zip – MLflow experiment evidence

## Model Performance

Gemini V2:
- Accuracy: 87.50%
- Macro Precision: 0.9036
- Macro Recall: 0.8750
- Macro F1: 0.8743

See the evaluation CSV files for detailed results.

## Technologies

- Python
- Pandas
- Scikit-learn
- TF-IDF
- Logistic Regression
- Google Gemini API
- MLflow
- Matplotlib

## Limitations

The evaluation uses a 40-complaint test sample. Results should be treated as an initial assessment rather than evidence of production readiness. Human review is recommended for ambiguous complaints.