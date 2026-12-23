"""Read the three original files and preserve missing observations."""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
BRANDS = ["Nykaa", "Purplle", "Tira"]
CATEGORIES = [
    "Brand",
    "Campaign_Type",
    "Target_Audience",
    "Language",
    "Customer_Segment",
]
NUMBERS = [
    "Duration",
    "Impressions",
    "Clicks",
    "Leads",
    "Conversions",
    "Acquisition_Cost",
    "Engagement_Score",
]
FIELDS = set(
    CATEGORIES[1:] + NUMBERS + ["Campaign_ID", "Revenue", "Channel_Used", "ROI", "Date"]
)


def load_data(folder=DATA / "raw"):
    """Use the filename to retain brand even if the ID is missing."""
    frames = []
    for brand in BRANDS:
        frame = pd.read_csv(folder / f"{brand.lower()}_campaign_data_with_nulls.csv")
        frame.columns = frame.columns.str.strip()
        if set(frame.columns) != FIELDS:
            raise ValueError(f"Unexpected columns in {brand}")
        frame["Brand"] = brand
        frames.append(frame)
    return pd.concat(frames, ignore_index=True)


def clean_data(raw):
    """Keep incomplete rows for descriptive statistics. Never fill outcomes."""
    df = raw.drop_duplicates().copy()
    for col in CATEGORIES + ["Campaign_ID", "Channel_Used"]:
        df[col] = df[col].str.strip().replace("", np.nan)
    df["Date"] = pd.to_datetime(df.Date, format="%d-%m-%Y", errors="coerce")
    for col in NUMBERS + ["Revenue", "ROI"]:
        values = pd.to_numeric(df[col], errors="coerce")
        df[col] = values.where(np.isfinite(values))
        if col != "ROI":
            df[col] = df[col].where(df[col] >= 0)
    for col in ["Duration", "Acquisition_Cost"]:
        df[col] = df[col].where(df[col] > 0)
    return df.reset_index(drop=True)


def read_processed():
    """Load the local analysis file with dates restored."""
    return pd.read_csv(
        DATA / "processed/engineered_campaign_data.csv", parse_dates=["Date"]
    )


if __name__ == "__main__":
    from src.audit import report
    from src.features import create_features

    raw = load_data()
    cleaned = clean_data(raw)
    engineered = create_features(cleaned)
    folder = DATA / "processed"
    folder.mkdir(exist_ok=True)
    cleaned.to_csv(folder / "cleaned_campaign_data.csv", index=False)
    engineered.to_csv(folder / "engineered_campaign_data.csv", index=False)
    report(raw, engineered)
    print(len(raw), len(cleaned), len(engineered))
