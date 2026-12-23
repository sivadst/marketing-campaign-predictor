"""Shared inference for the local demo and Streamlit."""

import json
from math import isfinite

import joblib
import pandas as pd

from src.features import CHANNELS, INPUTS, encode_channels
from src.preprocess import NUMBERS, ROOT


def load_models(folder=ROOT / "models"):
    """Load only trusted locally trained artifacts."""
    info = json.loads((folder / "model_metadata.json").read_text(encoding="utf8"))
    revenue = joblib.load(folder / "revenue_model.joblib")
    profit = joblib.load(folder / "profit_model.joblib")
    for model in [revenue, profit]:
        if list(model.feature_names_in_) != INPUTS or info["features"] != INPUTS:
            raise ValueError("Model schema changed. Retrain the models.")
    return info, revenue, profit


def validate(row, info):
    """Require complete, in-range scenario values and a consistent funnel."""
    for key in NUMBERS:
        low, _, high = info["ranges"][key]
        value = row[key]
        if not isfinite(value) or not low <= value <= high:
            raise ValueError(f"{key} must be between {low:g} and {high:g}.")
        if key not in ["Acquisition_Cost", "Engagement_Score"] and value != int(value):
            raise ValueError(f"{key} needs a whole number.")
    if not row["Channel_Used"] or not set(row["Channel_Used"].split(", ")).issubset(
        CHANNELS
    ):
        raise ValueError("Select at least one known channel.")
    if len(row["Channel_Used"].split(", ")) > 3:
        raise ValueError("Choose up to three channels, as observed in the data.")
    if not row["Impressions"] >= row["Clicks"] >= row["Leads"] >= row["Conversions"]:
        raise ValueError("Check that impressions ≥ clicks ≥ leads ≥ conversions.")


def predict_campaign(row, models):
    """Return two independent estimates plus the accounting comparison."""
    info, revenue, profit = models
    validate(row, info)
    X = encode_channels(pd.DataFrame([row]))[INPUTS]
    amount = float(revenue.predict(X)[0])
    spend = float(row["Acquisition_Cost"] * row["Conversions"])
    return {
        "revenue": amount,
        "spend": spend,
        "roi": amount / spend - 1,
        "surplus": amount - spend,
        "profit": int(profit.predict(X)[0]),
    }
