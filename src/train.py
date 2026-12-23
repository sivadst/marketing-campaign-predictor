"""Run from the project root with python -m src.train."""

import json
import platform
from importlib.metadata import version

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    classification_report,
    confusion_matrix,
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)
from sklearn.model_selection import (
    GridSearchCV,
    KFold,
    StratifiedKFold,
    train_test_split,
)
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor

from src.features import INPUTS
from src.preprocess import CATEGORIES, NUMBERS, ROOT, read_processed

MODELS = ROOT / "models"
SEED = 42


def split_data(df):
    """Reserve the same rows across tasks, including incomplete outcomes."""
    groups = df.Profit_Flag.fillna(-1).astype(int)
    return train_test_split(df, test_size=0.2, stratify=groups, random_state=SEED)


def pipeline(model):
    """Each clone learns its own replacements and categories inside its fold."""
    numeric = [col for col in INPUTS if col not in CATEGORIES]
    numbers = make_pipeline(
        SimpleImputer(strategy="median", add_indicator=True), StandardScaler()
    )
    text = make_pipeline(
        SimpleImputer(strategy="constant", fill_value="Unknown"),
        OneHotEncoder(handle_unknown="ignore", sparse_output=False),
    )
    prepare = ColumnTransformer(
        [("numbers", numbers, numeric), ("text", text, CATEGORIES)]
    )
    return Pipeline([("prepare", prepare), ("model", model)])


def candidates(classify):
    """Compare linear effects, one tree and an average of trees."""
    if classify:
        yield DummyClassifier(strategy="most_frequent"), {}
        yield (
            LogisticRegression(max_iter=500),
            {"model__C": [0.1, 1], "model__class_weight": [None, "balanced"]},
        )
        tree, forest = DecisionTreeClassifier, RandomForestClassifier
    else:
        yield DummyRegressor(), {}
        yield LinearRegression(), {}
        tree, forest = DecisionTreeRegressor, RandomForestRegressor
    yield tree(random_state=SEED, min_samples_leaf=50), {"model__max_depth": [5, 10]}
    yield (
        forest(
            random_state=SEED,
            n_estimators=32,
            min_samples_leaf=30,
            max_features=0.75,
            n_jobs=4,
        ),
        {"model__max_depth": [7, 12]},
    )


def evaluate(y, prediction, classify):
    """Positive class is profit. Report class zero separately."""
    if classify:
        report = classification_report(y, prediction, output_dict=True, zero_division=0)
        return {
            "accuracy": accuracy_score(y, prediction),
            "precision": report["1"]["precision"],
            "recall": report["1"]["recall"],
            "F1": report["1"]["f1-score"],
            "balanced": balanced_accuracy_score(y, prediction),
            "minority_recall": report["0"]["recall"],
            "matrix": confusion_matrix(y, prediction).tolist(),
            "report": report,
        }
    mse = mean_squared_error(y, prediction)
    return {
        "MAE": mean_absolute_error(y, prediction),
        "MSE": mse,
        "RMSE": float(np.sqrt(mse)),
        "R2": r2_score(y, prediction),
        "negative_predictions": int((prediction < 0).sum()),
    }


def train_task(dev, holdout, target, name):
    """Rank on three development folds. Only the winner sees the holdout."""
    classify = target == "Profit_Flag"
    metric = "accuracy" if classify else "r2"
    fold = StratifiedKFold if classify else KFold
    cv = fold(3, shuffle=True, random_state=SEED)
    train = dev.dropna(subset=[target])
    test = holdout.dropna(subset=[target])
    X = train[INPUTS]
    dtype = int if classify else float
    y = train[target].astype(dtype)
    rows = []
    best = -np.inf
    for model, grid in candidates(classify):
        label = type(model).__name__
        search = GridSearchCV(
            pipeline(model),
            grid,
            scoring=metric,
            cv=cv,
            return_train_score=True,
            error_score="raise",
        )
        search.fit(X, y)
        i = search.best_index_
        details = search.cv_results_
        row = {
            "model": label,
            "train": details["mean_train_score"][i],
            "validation": search.best_score_,
            "std": details["std_test_score"][i],
            "params": search.best_params_,
        }
        rows.append(row)
        print(name, row, flush=True)
        if search.best_score_ > best:
            winner = search.best_estimator_
            selected = label
            best = search.best_score_
    path = MODELS / f"{name}_model.joblib"
    joblib.dump(winner, path, compress=3)
    fitted = joblib.load(path)
    truth = test[target].astype(dtype)
    pred = fitted.predict(test[INPUTS])
    scores = evaluate(truth, pred, classify)
    result = {
        "selected": selected,
        "cv": rows,
        "test": scores,
        "development": len(y),
        "holdout": len(test),
    }
    if name == "revenue":
        actual = pd.DataFrame({"actual": truth, "estimate": pred})
        result["calibration"] = (
            actual.groupby(
                pd.qcut(actual.estimate, 20, duplicates="drop"), observed=True
            )
            .mean()
            .to_dict("records")
        )
    if classify:
        result["classes"] = pd.concat([truth, y]).value_counts().to_dict()
    estimator = fitted["model"]
    if hasattr(estimator, "feature_importances_"):
        weights = estimator.feature_importances_
    else:
        weights = estimator.coef_.ravel()
    columns = fitted["prepare"].get_feature_names_out()
    importance = pd.Series(weights, index=columns)
    result["effects"] = importance.loc[importance.abs().nlargest(8).index].to_dict()
    return result


def write_report(meta):
    """Regenerate Markdown directly from measured scores."""
    lines = [
        "# Model evaluation",
        "Seed 42. One shared 80/20 split stratified by profit, non-profit and unavailable label. Known IDs are unique. Three shuffled development folds (stratified for profit). Select by mean R² or accuracy. Train and SD are fold statistics. Test only the refitted winner. See src/train.py for grids. Scores are fractions.",
    ]
    for name in ["revenue", "profit", "roi"]:
        task = meta[name]
        lines += [
            f"## {name.title()} · {task['selected']}",
            f"Development {task['development']:,} · test {task['holdout']:,}",
            "| Model | Train | Validation | SD | Best settings |\n|---|---:|---:|---:|---|",
        ]
        for row in task["cv"]:
            lines[-1] += (
                "\n| {model} | {train:.5f} | {validation:.5f} | {std:.5f} | {params} |".format(
                    **row
                )
            )
        scores = task["test"]
        lines.append(
            "Held-out metrics\n\n```json\n" + json.dumps(scores, indent=2) + "\n```"
        )
        if name == "profit":
            lines.append(
                f"Counts {task['classes']}. Matrix rows actual and columns predicted, order 0 then 1. Compare loss recall with zero from always predicting profit."
            )
        if name != "roi":
            value = scores["accuracy" if name == "profit" else "R2"]
            lines.append("GUVI 0.95 threshold " + ("PASS" if value >= 0.95 else "FAIL"))
    lines.append(
        "Revenue per conversion varies widely even at similar volumes. A linear fit cannot describe every basket and deep trees can fit noise. Compare the train gap with fold SD. Acquisition cost helps separate classes, but the unknown basket makes decisions near break-even uncertain. Collect independent product mix, basket history and discounts. Direct ROI is a benchmark. The dashboard uses revenue divided by inferred spend minus one for internal consistency."
    )
    (ROOT / "reports/model_evaluation.md").write_text(
        "\n\n".join(lines), encoding="utf8"
    )


def main():
    """Save the models, input ranges and evaluation evidence together."""
    MODELS.mkdir(exist_ok=True)
    dev, test = split_data(read_processed())
    schema = dev.dropna(subset=["Revenue"])
    meta = {
        "features": INPUTS,
        "python": platform.python_version(),
        "versions": {
            p: version(p)
            for p in [
                "pandas",
                "numpy",
                "scikit-learn",
                "joblib",
                "scipy",
                "streamlit",
                "plotly",
            ]
        },
        "choices": {c: sorted(schema[c].dropna().unique()) for c in CATEGORIES},
        "ranges": {
            c: [schema[c].min(), schema[c].median(), schema[c].max()] for c in NUMBERS
        },
    }
    for name, target in [
        ("revenue", "Revenue"),
        ("profit", "Profit_Flag"),
        ("roi", "Validated_ROI"),
    ]:
        meta[name] = train_task(dev, test, target, name)
    (MODELS / "model_metadata.json").write_text(
        json.dumps(meta, indent=2), encoding="utf8"
    )
    write_report(meta)


if __name__ == "__main__":
    main()
