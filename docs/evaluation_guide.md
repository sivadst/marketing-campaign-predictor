# Live evaluation guide

## 30-minute agenda

Use minutes 0–3 for introductions, 3–15 for the [timed presentation and demo](../presentation/speaker_notes.md), 15–25 for five questions and 25–30 for feedback. Practice the [top twenty questions](viva_questions.md) first.

## Self-introduction · under three minutes

Hello, I’m SELVASIVA S. Today I’m presenting my GUVI Data Science capstone on multi-brand marketing campaigns. I chose to focus on a decision a marketing analyst has to make. When a campaign produces many conversions, how do we know whether the revenue covers the acquisition cost?

I used Python and Pandas to examine three campaign files. I checked the financial definition against the recorded ROI before creating labels. That check mattered because one interpretation made almost every campaign appear profitable. I then compared simple statistical models with decision trees and random forests, and built a Streamlit dashboard to explore the results.

I’ll show how the cleaning choices affect the labels, what the models can estimate and where they still make mistakes. I’ll also explain why the results fell short of the requested targets and what information could help improve them.

## Before sharing the screen

- [ ] Connect power, silence notifications and increase browser zoom if needed.
- [ ] Open presentation/project_presentation.pptx and presentation/speaker_notes.md.
- [ ] Open notebooks/EDA.ipynb, reports/data_quality_report.md and reports/model_evaluation.md.
- [ ] Open src/features.py, src/train.py, src/predict.py and app.py in that order.
- [ ] Launch the local Streamlit app using the README. Keep assets/screenshots available offline.
- [ ] Verify overview, one brand filter, example prediction, invalid funnel warning, reset and model metrics.
- [ ] Keep docs/viva_questions.md and docs/requirements_checklist.md ready. Avoid showing private source rows beyond the authorized evaluation.

## Five-minute emergency revision

1. **First minute** • 55,555 campaigns per file. No duplicate known IDs. Missing targets remain unknown.
2. **Second** • Cost per conversion times conversions gives spend. Validate against observed ROI. Zero return is class zero.
3. **Third** • Six multi-label channels. Remove answers and identifiers. Split once, tune within development and test winners.
4. **Fourth** • Revenue R² 0.7665. Accuracy 90.89%. Majority 76.08%. Minority recall 73.86%. Both goals unmet.
5. **Fifth** • Show one scenario and explain how a classifier can disagree with arithmetic ROI. Ask for basket history and later-period validation.

## Function walkthrough

| Module | Function | What to say |
|---|---|---|
| preprocess | load_data | Read and validate three schemas, add brand and stack records. |
| preprocess | clean_data | Remove exact repeats, parse types and mark impossible values missing. |
| preprocess | read_processed | Restore dates when loading the engineered file. |
| audit | report / section | Compute file profiles and cost comparisons, then format evidence tables. |
| features | encode_channels | Build one flag per known token, a missing flag and reciprocal cost. |
| features | create_features | Infer spend, calculate ROI and label only known returns. |
| analytics | compare | Group outcomes and display separate denominators. |
| analytics | channels | Compare participating campaigns and share additive revenue equally. |
| analytics | filter_rows | Combine exact categories, a channel flag and inclusive dates. |
| analytics | insights | Calculate group rankings and compare cost bands. |
| train | split_data | Create one reproducible split for all three tasks. |
| train | pipeline | Package imputation, scaling, encoding and the estimator. |
| train | candidates | Yield baseline and model families with small search grids. |
| train | evaluate | Compute task-specific errors or class metrics. |
| train | train_task | Cross-validate, select, save, reload and score one winner. |
| train | write_report | Turn measured results into the Markdown comparison. |
| train | main | Collect development ranges, versions and results in JSON. |
| predict | load_models | Check schema compatibility for trusted fitted models. |
| predict | validate | Reject unknown channels, impossible counts and range violations. |
| predict | predict_campaign | Transform the scenario once and report both decisions. |
| app | history / artifacts / get_history | Cache files, load models or request the authorized CSV. |
| app | metrics / plot | Render consistent KPI rows and interactive charts. |
| app | overview / analytics | Display summaries, filters and rankings. |
| app | predictor / performance | Run inference or compare saved metrics. |
| app | main | Route the sidebar selection to its view. |
| notebook | show | Label, save and display a figure. |

## Mathematics in plain language

Spend = conversions × unit acquisition cost. Surplus = revenue − spend. ROI = surplus / spend when spend is positive. A fraction of 0.20 means a 20% return. Positive surplus gives class 1. Each known channel receives revenue / number of listed channels for totals.

For a prediction error e = actual − estimate, MAE = mean(|e|), MSE = mean(e²), RMSE = √MSE and R² = 1 − sum(e²) / sum((actual − mean actual)²). A negative R² can occur when a model performs worse than the evaluation-set mean.

A positive means profit. TP and TN are correct positives and negatives. FP is an incorrect profit prediction and FN is a missed profit. Accuracy = (TP + TN) / total. Precision = TP / (TP + FP). Recall = TP / (TP + FN). F1 = 2 × precision × recall / (precision + recall). Loss recall = TN / (TN + FP). Balanced accuracy averages the two recalls.

Linear regression adds weighted inputs and an intercept. Logistic regression passes the result through 1 / (1 + exp(−score)). Trees ask threshold questions. A regression forest averages tree predictions and a classification forest averages class probabilities.
