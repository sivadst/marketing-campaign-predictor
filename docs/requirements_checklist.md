# GUVI requirements and evidence

Source numbers refer to the supplied Marketing Campaign Performance Prediction.docx.pdf. Additional deliverables follow the authorized master brief, sections 7–23. PASS means the implementation or artifact was verified locally. It does not predict a grade.

| Requirement | Source | Status | Implementation and verification |
|---|---|---|---|
| Review specification | pp. 1–9 | PASS | Objectives, glossary, evaluation and deliverables mapped below. See docs/project_documentation.md. |
| Inspect official files | pp. 2, 4–5 | PASS | src/audit.py and reports/data_quality_report.md, tests/test_preprocessing.py |
| Generate quality report | Brief 7 | PASS | reports/data_quality_report.md includes distributions, IQR counts and formula checks |
| Combine all brands | p. 2 | PASS | src/preprocess.py, tests/test_preprocessing.py verify 3 × 55,555 |
| Handle missing values | pp. 2–3 | PASS | src/train.py fold imputation and tests/test_preprocessing.py label exclusions |
| Remove confirmed duplicates | p. 3 | PASS | No observed repeats. Injected duplicate of a real row checked in tests/test_preprocessing.py |
| Standardize types and dates | p. 3 | PASS | src/preprocess.py and date assertions in tests/test_preprocessing.py |
| Investigate ROI | pp. 3, 5 | PASS | reports/data_quality_report.md compares three costs and two scales |
| Validate ROI | p. 3 | PASS | src/features.py, tests/test_features.py verify ROI and zero denominator |
| Profit_Flag | p. 3 | PASS | tests/test_features.py verifies break-even, profit and unavailable labels |
| Multi-label channels | p. 3 | PASS | src/features.py, tests/test_features.py check simultaneous flags and allocated totals |
| Cleaned CSV | p. 6 | PASS | data/processed/cleaned_campaign_data.csv, 166,665 records in private archive |
| Engineered CSV | p. 6 | PASS | data/processed/engineered_campaign_data.csv, tests/test_preprocessing.py |
| Execute notebook | pp. 3, 6 | PASS | notebooks/EDA.ipynb, 22 sections, two successful executions |
| Brand analysis | p. 3 | PASS | reports/figures/brand.png and reports/eda_report.md |
| Channel analysis | p. 3 | PASS | reports/figures/channel.png, tests/test_features.py |
| Campaign analysis | p. 3 | PASS | reports/figures/types.png and app.py analytics |
| Top and bottom campaigns | p. 3 | PASS | reports/figures/Highest.png and Lowest.png, notebook section 12 |
| Six required algorithms | p. 3 | PASS | src/train.py and reports/model_evaluation.md, additional direct ROI comparison |
| Tune hyperparameters | pp. 3–4 | PASS | GridSearchCV results and parameters in models/model_metadata.json |
| Prevent leakage | pp. 3, 6 | PASS | tests/test_features.py and tests/test_prediction.py check input list and split |
| Class imbalance | Brief 12 | PASS | Majority baseline, confusion matrix and minority recall in reports/model_evaluation.md |
| Regression metrics | p. 4 | PASS | All four measures replayed in tests/test_prediction.py |
| Classification metrics | p. 4 | PASS | Full class report, matrix and balanced accuracy in reports/model_evaluation.md |
| Revenue R² ≥ 0.95 | p. 4 | FAIL | 0.76652 on 31,658 held-out records, models/model_metadata.json |
| Profit accuracy ≥ 0.95 | p. 4 | FAIL | 0.90891 on 28,675 held-out records, models/model_metadata.json |
| Assess both thresholds | Brief 13 | PASS | docs/project_documentation.md discusses missing basket information and next experiments |
| Select best estimators | pp. 3–4 | PASS | Validation ranks reproduced in tests/test_prediction.py |
| Save and reload | p. 6 | PASS | models/revenue_model.joblib, profit_model.joblib, roi_model.joblib, test_holdout_replay |
| Streamlit dashboard | pp. 4–6 | PASS | app.py and tests/test_app.py exercise all five views, filters and empty results |
| Scenario inference | p. 4 | PASS | src/predict.py, tests/test_app.py and assets/screenshots/predictor.png |
| Recommendations | p. 4 | PASS | reports/business_insights.md and src/analytics.py |
| README | Brief 17 | PASS | README.md contains commands, verified screenshots and model comparisons |
| Final report | p. 7 | PASS | docs/project_documentation.md and five visually reviewed PDF pages |
| Editable presentation | Brief 19 | PASS | presentation/project_presentation.pptx, 10 slides rendered in desktop PowerPoint |
| Timed notes | Brief 19 | PASS | presentation/speaker_notes.md and embedded notes, 0–12 minutes |
| Interview preparation | Brief 20 | PASS | docs/viva_questions.md contains 72 questions, docs/evaluation_guide.md covers functions and formulas |
| Automated testing | Brief 21 | PASS | Nine pytest tests passed, see reports/verification.md |
| Clean environment | Brief 21 | PASS | requirements-dev.txt, second preprocessing, training, notebook execution and tests |
| Deployment preparation | Brief 15 | PASS | requirements.txt and docs/deployment_guide.md, local upload fallback tested without local data path |
| Live Community Cloud deployment | Brief 15 | BLOCKED | No verified authorized cloud deployment. Local browser smoke test only |
| Dedicated branch | Brief 22 | PASS | feature/guvi-complete-rebuild, local commits. No push or merge |
| Private submission | Brief 18, 23 | PASS | GUVI-Campaign-Intelligence.zip includes tracked project and five CSV files. Verify against reports/verification.md |

## Live rubric

| Category | Demonstration |
|---|---|
| Transformations | Trace one row from src/preprocess.py into src/features.py |
| README, documentation and insights | Open README.md, reports/business_insights.md and the PPTX |
| Reusable code | Show shared channel encoding in training and prediction |
| Presentation | Follow presentation/speaker_notes.md with a three-minute live demo |
| Task accomplishment | Run app.py, then show test evidence and both unmet thresholds |
| Five mock questions | Practice questions 3, 5, 8, 11 and 14 in docs/viva_questions.md |

