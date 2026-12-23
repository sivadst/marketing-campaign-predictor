# Model evaluation

Seed 42. One shared 80/20 split stratified by profit, non-profit and unavailable label. Known IDs are unique. Three shuffled development folds (stratified for profit). Select by mean R² or accuracy. Train and SD are fold statistics. Test only the refitted winner. See src/train.py for grids. Scores are fractions.

## Revenue · RandomForestRegressor

Development 126,703 · test 31,658

| Model | Train | Validation | SD | Best settings |
|---|---:|---:|---:|---|
| DummyRegressor | 0.00000 | -0.00001 | 0.00001 | {} |
| LinearRegression | 0.74104 | 0.74075 | 0.00204 | {} |
| DecisionTreeRegressor | 0.77615 | 0.75026 | 0.00121 | {'model__max_depth': 10} |
| RandomForestRegressor | 0.79207 | 0.76323 | 0.00198 | {'model__max_depth': 12} |

Held-out metrics

```json
{
  "MAE": 157623.01599629273,
  "MSE": 56484878308.788605,
  "RMSE": 237665.47563495336,
  "R2": 0.7665220526187199,
  "negative_predictions": 0
}
```

GUVI 0.95 threshold FAIL

## Profit · RandomForestClassifier

Development 114,701 · test 28,675

| Model | Train | Validation | SD | Best settings |
|---|---:|---:|---:|---|
| DummyClassifier | 0.76081 | 0.76081 | 0.00000 | {} |
| LogisticRegression | 0.91177 | 0.91140 | 0.00035 | {'model__C': 0.1, 'model__class_weight': None} |
| DecisionTreeClassifier | 0.91289 | 0.91194 | 0.00057 | {'model__max_depth': 5} |
| RandomForestClassifier | 0.91510 | 0.91231 | 0.00037 | {'model__max_depth': 7} |

Held-out metrics

```json
{
  "accuracy": 0.9089102005231038,
  "precision": 0.9213285946206836,
  "recall": 0.962460466608608,
  "F1": 0.9414454806312769,
  "balanced": 0.8505069903763367,
  "minority_recall": 0.7385535141440653,
  "matrix": [
    [
      5065,
      1793
    ],
    [
      819,
      20998
    ]
  ],
  "report": {
    "0": {
      "precision": 0.8608089734874235,
      "recall": 0.7385535141440653,
      "f1-score": 0.7950086328676816,
      "support": 6858.0
    },
    "1": {
      "precision": 0.9213285946206836,
      "recall": 0.962460466608608,
      "f1-score": 0.9414454806312769,
      "support": 21817.0
    },
    "accuracy": 0.9089102005231038,
    "macro avg": {
      "precision": 0.8910687840540535,
      "recall": 0.8505069903763367,
      "f1-score": 0.8682270567494792,
      "support": 28675.0
    },
    "weighted avg": {
      "precision": 0.906854538413817,
      "recall": 0.9089102005231038,
      "f1-score": 0.9064231998304839,
      "support": 28675.0
    }
  }
}
```

Counts {1: 109083, 0: 34293}. Matrix rows actual and columns predicted, order 0 then 1. Compare loss recall with zero from always predicting profit.

GUVI 0.95 threshold FAIL

## Roi · LinearRegression

Development 114,701 · test 28,675

| Model | Train | Validation | SD | Best settings |
|---|---:|---:|---:|---|
| DummyRegressor | 0.00000 | -0.00001 | 0.00001 | {} |
| LinearRegression | 0.81928 | 0.81879 | 0.00236 | {} |
| DecisionTreeRegressor | 0.81941 | 0.81400 | 0.00295 | {'model__max_depth': 5} |
| RandomForestRegressor | 0.82694 | 0.81498 | 0.00335 | {'model__max_depth': 7} |

Held-out metrics

```json
{
  "MAE": 1.1186979739941065,
  "MSE": 3.6441397224712424,
  "RMSE": 1.9089629966217896,
  "R2": 0.819519374749828,
  "negative_predictions": 5967
}
```

Revenue per conversion varies widely even at similar volumes. A linear fit cannot describe every basket and deep trees can fit noise. Compare the train gap with fold SD. Acquisition cost helps separate classes, but the unknown basket makes decisions near break-even uncertain. Collect independent product mix, basket history and discounts. Direct ROI is a benchmark. The dashboard uses revenue divided by inferred spend minus one for internal consistency.