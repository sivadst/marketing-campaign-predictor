"""Fixed channel vocabulary verified in the source files."""

from src.preprocess import CATEGORIES, NUMBERS

CHANNELS = ["Email", "Facebook", "Google", "Instagram", "WhatsApp", "YouTube"]
FLAGS = ["Via_" + name for name in CHANNELS]
INPUTS = CATEGORIES + NUMBERS + FLAGS + ["Channel_missing", "Cost_inverse"]


def encode_channels(df):
    """A combination has one active flag per channel. Missing has its own flag."""
    out = df.copy()
    values = df.Channel_Used.fillna("").str.replace(", ", ",", regex=False)
    tokens = "," + values + ","
    for name in CHANNELS:
        out["Via_" + name] = tokens.str.contains("," + name + ",", regex=False).astype(
            int
        )
    out["Channel_missing"] = values.eq("").astype(int)
    out["Cost_inverse"] = 1 / df.Acquisition_Cost.where(df.Acquisition_Cost > 0)
    return out


def create_features(df):
    """Use full precision for the sign. Keep the supplied rounded ROI for audit."""
    out = encode_channels(df)
    out["Spend"] = (df.Acquisition_Cost * df.Conversions).where(df.Conversions > 0)
    out["Validated_ROI"] = df.Revenue / out.Spend.where(out.Spend > 0) - 1
    out["Profit_Flag"] = out.Validated_ROI.astype("Float64").gt(0).astype("Int64")
    return out
