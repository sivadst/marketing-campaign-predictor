# Campaign Intelligence
SELVASIVA S | GUVI Data Science | Multi-brand campaign analysis

## Abstract
Across 166,665 official campaign records, a random forest estimated revenue with a test R² of 0.7665. A separate forest classified profitability with 90.89% accuracy. Both fell below the requested thresholds. A cost-definition check changed the interpretation of profitability and made the minority class measurable.

## Introduction
Nykaa, Purplle and Tira share a campaign schema. Comparing their results requires consistent treatment of unknown values, overlapping channels and cost units. This study uses monetary units because the specification supplies no currency.

## Problem statement
A marketing analyst needs to identify campaigns worth reviewing, estimate revenue for a stated funnel and recognize spending that may exceed returns. A model can rank scenarios, but it cannot determine which channel caused a purchase.

## Objectives and scope
Combine the files, audit the recorded return, compare campaign groups, predict revenue and classify whether revenue covers inferred acquisition spend. Report ROI both as an arithmetic consequence of the revenue estimate and as a separately evaluated regression benchmark. Clicks, leads and conversions are required for scenarios. A genuine launch forecast needs a different set of inputs.

## Dataset description
Each official file has 55,555 rows and 16 fields. Dates span 1 July 2024 to 24 June 2025. Campaign type, target audience, language, channel mix and customer segment describe context. Duration, impressions, clicks, leads, conversions and engagement measure activity. Revenue, acquisition cost and reported ROI describe financial outcomes. Filename supplies brand.

## Data preprocessing
The audit found no exact duplicates or repeated known IDs. The 5,417 rows without identifiers remain distinct. A repeated missing ID alone is insufficient evidence of duplication. Parsing dates day first preserved every known date. No observed funnel stage exceeded the preceding stage. The pipeline keeps outliers because high sales volumes can be genuine.

All 166,665 rows remain in the two exports. Summaries skip missing observations for each field. Missing revenue excludes 8,304 rows from revenue training. The profit and direct ROI tasks require all three financial inputs, leaving 143,376 eligible rows. Reported ROI alone never supplies a missing target. This choice can bias results if incomplete campaigns systematically differ.

## Feature engineering
The specification calls acquisition cost a run cost. On 136,312 comparable records, treating it as cost per conversion yields mean absolute ROI discrepancy 0.002532. Of these comparisons 98.53% agree within 0.005. Treating it as the total yields a discrepancy above 6,445 across 143,158 available pairs. The fractional convention also fits much better than a percentage scale.

Spend equals acquisition cost multiplied by conversions. Validated ROI equals revenue divided by positive spend minus one. Profit requires ROI strictly above zero. A zero denominator is undefined. Rounded source returns disagree in sign classification on 174 paired rows. Retain both columns and use full calculated precision consistently.

Each of six channels receives a binary flag. An additional flag distinguishes missing channel lists. The inverse of positive unit cost lets linear regression describe the curved cost-return relationship. It uses no revenue. Exclude IDs, dates, revenue, returns, surplus and profit flags from predictors. Date is reserved for trends because the observation period covers only one cycle.

## Exploratory data analysis
Mean revenue of 513,827 exceeds the median of 358,872. High values pull up the mean. Conversion volume correlates with revenue at 0.879. Revenue per conversion ranges from 200 to 800, so similar volumes can have substantially different returns. Treat the last month as partial and exclude undated rows from time charts.

Nykaa averages 515,670 units, Purplle 513,568 and Tira 512,244. Paid Ads averages 517,694 against 509,834 for SEO. Email leads associated mean revenue at 517,228. A campaign appears in all participating channel means. Additive revenue splits equally among those channels. Revenue without known channels remains unassigned.

## Model building
One seed-42 split holds out 20% of all rows, stratified by positive, non-positive and unknown labels. Each task then drops only unavailable outcomes. Training folds fit median imputation with missing indicators, numeric scaling and a constant Unknown category followed by one-hot encoding. An unseen category has zero indicators for its field. Separate pipelines keep learned transformations independent.

Dummy estimators establish a reference. Linear regression and logistic regression test simple relationships. Decision trees learn thresholds. Forests average 32 trees to reduce sensitivity to one sample. Three-fold grid search compares depths 5 and 10 for single trees and 7 and 12 for forests. Logistic regression compares C of 0.1 and 1 with and without balanced weights. Selection uses mean validation R² or accuracy. The winning configuration refits on the development set before the final test.

## Model evaluation
Revenue validation R² was 0.74075 for linear regression, 0.75026 for one tree and 0.76323 for the forest. The forest trained at 0.79207 on average, indicating some overfit. Its fold standard deviation was 0.00198. On 31,658 held-out observations it earned R² 0.76652, MAE 157,623.02, MSE 56,484,878,308.79 and RMSE 237,665.48. No negative revenue predictions occurred.

Profit validation accuracy was 76.08% for the majority rule, 91.14% for logistic regression, 91.19% for one tree and 91.23% for the forest. The last two differ by about one fold standard deviation. The forest recorded 90.89% test accuracy, 92.13% precision, 96.25% recall and 94.14% F1. Balanced accuracy was 85.05%. The test contained 5,065 true negatives, 1,793 false positives, 819 false negatives and 20,998 true positives.

The model catches 73.86% of loss or flat outcomes. False positives matter because an analyst could back an unprofitable campaign. The GUVI revenue R² and classification accuracy goals of 0.95 are unmet. Direct ROI linear regression scored 0.81952 R² with RMSE 1.909 in fractional units. This supplementary score does not replace the revenue score.

## Dashboard implementation
Five Streamlit views cover overview metrics, filters and rankings, prediction, model evidence and business insights. Cached local data and fitted pipelines avoid retraining on interactions. The form checks training ranges and a descending funnel. It reports revenue, inferred spend, surplus, derived ROI and a separate classification decision. Estimates may disagree because minimizing squared error and predicting the more likely class answer different questions.

## Business insights
Conversions account for about 74% of revenue forest impurity importance. Unit cost and its inverse jointly account for about 93% of profit forest importance. These related features share information. Their importance reflects the label formula and does not establish a causal effect.

Among labeled campaigns at or above 429.26 cost per conversion, 20.9% earned positive ROI versus 94.5% below that level. Review expensive bids alongside expected basket values. Test budget changes within comparable campaigns before scaling them. Brand average differences alone are too small to justify a wholesale shift.

## Challenges and solutions
Treating unit cost as total cost would leave only 11 non-positive cases among 150,601 comparable campaigns. Checking the formula against recorded returns prevented a misleading high accuracy. Keeping original values makes the decision reversible. Explicit channel allocation prevents inflating totals.

## Limitations
Unknown product mix and basket size constrain predictive accuracy. Missing identifiers prevent proving every anonymous row is independent. Cost rounding can affect near-zero outcomes. Spend represents inferred acquisition expense alone. Positive ROI here does not establish accounting profit after all expenses. Random holdout performance describes similar campaigns and offers no guarantee under future changes.

## Conclusion and future scope
Use the tool to compare scenarios and flag campaigns for review. Collect product mix, historical order values, discounts, complete spend and stable identifiers. Reassess on a later time window, study error by brand and design a separate pre-launch experiment using only planned inputs.

## References
GUVI, Marketing Campaign Performance Prediction.docx.pdf, pages 1 to 7. Official Nykaa, Purplle and Tira CSVs linked in data/README.md. Reproducible evidence appears in reports/data_quality_report.md, reports/eda_report.md, reports/model_evaluation.md, reports/business_insights.md and notebooks/EDA.ipynb.
