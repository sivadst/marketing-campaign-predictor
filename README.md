# Campaign Intelligence

**Multi-Brand Marketing Campaign Performance Analysis and Prediction Using Python and Machine Learning**

[SELVASIVA S](https://github.com/sivadst) · HCL GUVI Zen Class · Data Science

How much revenue might a campaign generate at a given conversion volume, and will it recover acquisition spend? This project compares Nykaa, Purplle and Tira, estimates revenue and classifies positive return. It requires observed or hypothetical funnel activity. It cannot validate a pre-launch forecast.

![Executive overview showing observed revenue, spend and monthly changes](assets/screenshots/overview.png)

## Run locally in Windows PowerShell

Use Python 3.11. The private submission includes the CSVs. For a Git checkout, download the [official GUVI files](data/README.md) into Downloads before copying them.

```powershell
py -3.11 -m venv .venv
$python = ".\.venv\Scripts\python.exe"
& $python -m pip install -r requirements-dev.txt
New-Item -ItemType Directory -Force data/raw
foreach ($brand in "nykaa","purplle","tira") {
    Copy-Item "$HOME/Downloads/${brand}_campaign_data_with_nulls.csv" data/raw/
}
& $python -m src.preprocess
& $python -m src.train
& $python -m nbconvert --to notebook --execute --inplace notebooks/EDA.ipynb
& $python -m pytest -q
& $python -m streamlit run app.py
```

For a quick demonstration with the complete private package, install requirements.txt and run the final command. Use only trusted model files. [Cloud setup and checks](docs/deployment_guide.md).

## From records to decisions

```mermaid
flowchart LR
    A[Three CSVs] --> B[Clean and audit]
    B --> C[Encode channels and validate ROI]
    C --> D[Notebook and reports]
    C --> E[Split and tune pipelines]
    E --> F[Saved estimators and metrics]
    F --> G[Streamlit]
    C --> G
```

Pandas and NumPy handle data. Scikit-learn pipelines and Joblib handle training and persistence. Matplotlib and Seaborn support notebook analysis. Plotly powers the Streamlit charts. Pytest checks data, models and UI.

All 166,665 rows survived duplicate checks. Original ROI agrees closely with revenue divided by **cost per conversion × conversions**, minus one. Preserve source ROI and classify strictly positive recalculated ROI as profit. The 158,361 observed revenues and 143,376 validated labels define separate training populations. Use six channel indicators and a missing marker. Learn numeric medians, scaling and category encoding within each fold. Exclude identifiers and outcomes from inputs.

## Model evidence

Three-fold development means determine selection. For classification the score is accuracy. For regression it is R². Dummies use the training mean or majority class. Only the winning pipeline per task sees its final holdout.

| Candidate | Revenue R² | Profit accuracy | Direct ROI R² |
|---|---:|---:|---:|
| Dummy | −0.00001 | 76.08% | −0.00001 |
| Linear / logistic | 0.74075 | 91.14% | **0.81879** |
| Decision tree | 0.75026 | 91.19% | 0.81400 |
| Random forest | **0.76323** | **91.23%** | 0.81498 |

| Selected model | Test size | Held-out result | GUVI threshold |
|---|---:|---|---|
| Revenue random forest | 31,658 | R² 0.76652 · MAE 157,623.02 · MSE 56,484,878,308.79 · RMSE 237,665.48 | 0.95 unmet |
| Profit random forest | 28,675 | Accuracy 90.89% · precision 92.13% · recall 96.25% · F1 94.14% | 95% unmet |
| Direct ROI linear regression | 28,675 | R² 0.81952 · RMSE 1.909 | Supplementary |

The classifier identifies 73.86% of non-profitable cases. Balanced accuracy is 85.05%. The small validation advantage over one tree merits caution. [Evaluation details](reports/model_evaluation.md) include fold variation and the confusion matrix.

![Example scenario with separate classifier and revenue estimates](assets/screenshots/predictor.png)

## Business interpretation

- Nykaa averaged 515,670 units and Tira 512,244. Compare campaign mix before moving budgets on a small gap.
- Email ranked first by associated mean revenue. For additive channel totals each known channel receives an equal share.
- Only 20.9% of labeled campaigns in the highest unit-cost quarter earned positive ROI. Cost enters ROI directly. Review bids and test changes on matched campaigns.
- Revenue per conversion spans 200–800 units. Gather independent basket history, discounts and product mix. Check later months separately before operational use.

## Project map

```text
app.py                       Streamlit entry point
.streamlit/config.toml       theme
data/{raw,processed}/        private inputs and generated CSVs
src/                         preprocess, audit, features, analytics, train, predict
notebooks/EDA.ipynb          executed investigation
models/                      three fitted pipelines and JSON metadata
reports/                     quality, EDA, model evaluation, business insights, figures/
tests/                       data, feature, inference and app checks
assets/screenshots/          local Chrome captures
docs/                        project report, evaluation, viva, deployment and checklist
presentation/                editable PowerPoint and speaker notes
requirements*.txt            runtime and development dependencies
LICENSE                      MIT terms for code
```

[Project report](docs/project_documentation.pdf) · [Rubric evidence](docs/requirements_checklist.md) · [Live evaluation](docs/evaluation_guide.md) · [Viva](docs/viva_questions.md) · [Slides](presentation/project_presentation.pptx)

The [MIT license](LICENSE) covers project code. GUVI retains separate dataset terms. Keep row-level files and the submission archive private.
