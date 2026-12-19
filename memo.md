# Halden Complaint Triage – Case Study Memo

## Situation
Halden receives consumer financial complaints across multiple financial products. Manual routing can delay resolution and create inconsistent categorisation. The objective was to develop and compare automated complaint-routing approaches across eight operational desks.

## What I built
- Prepared a dataset of 20,000 complaints, applying narrative-quality, duplicate and suspected-PII filters.
- Created a balanced evaluation set of 40 complaints, with five complaints per desk.
- Developed a classical machine-learning router using TF-IDF and Logistic Regression.
- Developed a Gemini-based LLM router using structured prompts and JSON outputs.
- Conducted error analysis, a prompt-correction task gate and a preliminary complaint-distribution drift assessment.
- Recorded the classical ML experiment using MLflow.

## Results

| Evaluation metric | Classical ML | Gemini V2 |
|---|---:|---:|
| Accuracy | 80.00% | 87.50% |
| Macro precision | 0.8445 | 0.9036 |
| Macro recall | 0.8000 | 0.8750 |
| Macro F1 | 0.8016 | 0.8743 |

The majority-class baseline on the balanced evaluation set was 12.50%. Both approaches performed substantially above this baseline. Gemini V2 achieved higher accuracy and macro F1 on the 40-complaint evaluation set.

The main classification challenges involved complaints where the underlying financial product overlapped with a secondary issue, particularly credit-card reporting and payment-related servicing.

The drift assessment also showed a change in complaint composition: Credit reporting declined from 60.43% to 53.55%, while Bank and transfers increased from 9.86% to 14.40%. This indicates a distribution shift, not proven model-performance deterioration.

## What I would deploy
I would recommend a controlled pilot using the Gemini router as a decision-support tool, with human review for ambiguous or low-confidence cases. The classical ML model can serve as a comparison baseline and an alternative routing mechanism. Fully automated routing should be considered only after broader validation.

## Risks
- The evaluation set contains only 40 complaints and may not represent all complaint types.
- Overlapping product and issue descriptions can cause misclassification.
- LLM responses may vary and depend on external API availability.
- Customer narratives may contain personal or sensitive information.
- Prompt injection and incorrect classifications require appropriate safeguards.

## What I would monitor
- Accuracy, macro F1 and desk-wise classification performance.
- Human overrides and complaint re-routing rates.
- Changes in complaint volumes and category distribution.
- API availability, response latency and operating costs.
- Emerging complaint themes and recurring classification errors.

**Conclusion:** Gemini V2 demonstrated stronger performance in this initial evaluation. A human-supervised pilot, supported by continuous monitoring and further validation, is the recommended next step.