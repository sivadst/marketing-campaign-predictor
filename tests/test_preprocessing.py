import pandas as pd

from src.preprocess import BRANDS, FIELDS, clean_data, load_data, read_processed


def test_official_files():
    raw = load_data()
    assert set(raw) == FIELDS | {"Brand"}
    assert raw.groupby("Brand").size().to_dict() == dict.fromkeys(BRANDS, 55555)
    assert raw.Campaign_ID.dropna().is_unique
    assert not raw.duplicated().any()
    assert raw.Revenue.isna().sum() == 8304
    df = read_processed()
    assert len(df) == 166665
    assert df.Date.isna().sum() == 8099
    assert df.Date.iloc[0] == pd.Timestamp("2025-04-29")
    assert df.Revenue.isna().equals(raw.Revenue.isna())
    assert df.Profit_Flag.value_counts().to_dict() == {0: 34293, 1: 109083}
    assert (
        df.loc[
            df[["Conversions", "Revenue", "Acquisition_Cost"]].isna().any(axis=1),
            "Profit_Flag",
        ]
        .isna()
        .all()
    )


def test_cleaning():
    raw = load_data().head(3)
    raw.loc[0, "Revenue"] = -1
    raw.loc[1, "Date"] = "bad"
    result = clean_data(pd.concat([raw, raw]))
    assert len(result) == 3
    assert pd.isna(result.loc[0, "Revenue"])
    assert pd.isna(result.loc[1, "Date"])
