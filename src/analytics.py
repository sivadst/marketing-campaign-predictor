"""Common descriptive summaries. Missing outcomes never become zeros."""

import pandas as pd

from src.features import CHANNELS


def compare(df, field):
    """Compare available outcomes and keep the denominators visible."""
    return (
        df.groupby(field, dropna=False)
        .agg(
            campaigns=("Brand", "size"),
            observed=("Revenue", "count"),
            mean_revenue=("Revenue", "mean"),
            median_roi=("Validated_ROI", "median"),
            mean_roi=("Validated_ROI", "mean"),
            labeled=("Profit_Flag", "count"),
            profit_rate=("Profit_Flag", "mean"),
            median_cost=("Acquisition_Cost", "median"),
        )
        .sort_values("mean_revenue", ascending=False)
    )


def channels(df):
    """Count associations, splitting revenue equally for additive totals."""
    rows = []
    count = df[["Via_" + c for c in CHANNELS]].sum(axis=1)
    allocation = df.Revenue / count.where(count > 0)
    for name in CHANNELS:
        mask = df["Via_" + name].eq(1)
        rows.append(
            [
                name,
                int(mask.sum()),
                df.loc[mask, "Revenue"].mean(),
                allocation[mask].sum(min_count=1),
                df.loc[mask, "Profit_Flag"].mean(),
            ]
        )
    return (
        pd.DataFrame(
            rows,
            columns=[
                "Channel",
                "campaigns",
                "mean_revenue",
                "allocated",
                "profit_rate",
            ],
        )
        .set_index("Channel")
        .sort_values("mean_revenue", ascending=False)
    )


def filter_rows(df, filters, channel, dates):
    """Use inclusive dates. An unset range also retains unknown dates."""
    for col, value in filters.items():
        if value != "All":
            df = df[df[col] == value]
    if channel != "All":
        df = df[df["Via_" + channel] == 1]
    if len(dates) == 2:
        df = df[df.Date.between(pd.Timestamp(dates[0]), pd.Timestamp(dates[1]))]
    return df


def insights(df):
    """Build ranked observations from the current evidence."""
    messages = []
    for field in ["Brand", "Campaign_Type", "Customer_Segment", "Target_Audience"]:
        table = compare(df.dropna(subset=[field]), field)
        high, low = table.index[0], table.index[-1]
        messages.append(
            f"{field.replace('_', ' ')} · {high} averaged {table.mean_revenue.iloc[0]:,.0f} revenue units versus {low} at {table.mean_revenue.iloc[-1]:,.0f}."
        )
    table = channels(df)
    messages.append(
        f"{table.index[0]} led associated mean revenue at {table.mean_revenue.iloc[0]:,.0f}. Campaigns can use multiple channels. Test one channel at a time before shifting budget."
    )
    known = df.dropna(subset=["Profit_Flag"])
    expensive = known.Acquisition_Cost.ge(known.Acquisition_Cost.quantile(0.75))
    messages.append(
        f"At unit cost ≥ {known.Acquisition_Cost.quantile(0.75):,.2f}, {known.loc[expensive, 'Profit_Flag'].mean():.1%} earned positive ROI versus {known.loc[~expensive, 'Profit_Flag'].mean():.1%} below that level. Review these bids first. Cost enters the label mathematically."
    )
    return messages
