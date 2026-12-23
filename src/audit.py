"""Compute the evidence behind the cost assumption and cleaning rules."""

from src.preprocess import ROOT, CATEGORIES, NUMBERS
import numpy as np


def report(raw, df):
    """Write the raw profiles and compare candidate ROI formulas."""
    lines = [
        "# Data quality audit",
        "Counts include missing observations unless stated.",
    ]

    def section(title, table):
        lines.append(f"## {title}\n\n```\n{table.to_string()}\n```")

    summary = raw.groupby("Brand").size().to_frame("rows")
    summary["columns_before_brand"] = raw.shape[1] - 1
    summary["duplicate_rows"] = raw.duplicated().groupby(raw.Brand).sum()
    ids = raw.dropna(subset=["Campaign_ID"])
    summary["repeated_known_ID"] = (
        ids.duplicated(["Brand", "Campaign_ID"]).groupby(ids.Brand).sum()
    )
    section("Files", summary)
    lines.append(
        f"Known IDs repeated globally: {ids.Campaign_ID.duplicated().sum()}. Missing IDs remain anonymous."
    )
    schema = raw.isna().groupby(raw.Brand).sum().T
    schema["total"] = raw.isna().sum()
    schema["percent"] = (raw.isna().mean() * 100).round(3)
    schema["type"] = raw.dtypes
    schema["distinct"] = raw.nunique()
    section("Missing fields and original types", schema)
    for col in CATEGORIES + ["Channel_Used"]:
        values = raw[col].dropna()
        if col == "Channel_Used":
            values = values.str.split(",").explode()
        unique = sorted(values.str.strip().unique())
        lines.append(
            f"**{col}** {', '.join(unique)}. Edge spaces {values.ne(values.str.strip()).sum()} (includes spaces after commas). Case variants {len(unique) - len(set(v.lower() for v in unique))}."
        )
    num = raw.select_dtypes("number")
    stats = num.describe().T
    q = stats["75%"] - stats["25%"]
    stats["IQR_outliers"] = (
        (num < stats["25%"] - 1.5 * q) | (num > stats["75%"] + 1.5 * q)
    ).sum()
    stats["zeros"] = num.eq(0).sum()
    stats["negative"] = num.lt(0).sum()
    stats["infinite"] = np.isinf(num).sum()
    section("Numeric profile (50% is median)", stats.round(3))
    section("Pairwise Pearson correlation", num.corr().round(3))
    section(
        "Brand means",
        df.groupby("Brand")[
            [
                "Revenue",
                "Conversions",
                "Acquisition_Cost",
                "Validated_ROI",
                "Profit_Flag",
            ]
        ]
        .mean()
        .round(5),
    )
    lines.append(
        f"Rows from import {len(raw):,} to exact deduplication {len(df):,} to type conversion and encoding {len(df):,}. Dates DD-MM-YYYY span {df.Date.min().date()} to {df.Date.max().date()}. Invalid dates {raw.Date.count() - df.Date.count()}."
    )
    section(
        "New missing values after validity checks",
        raw[NUMBERS + ["Revenue", "ROI"]].count()
        - df[NUMBERS + ["Revenue", "ROI"]].count(),
    )
    for a, b in zip(
        ["Impressions", "Clicks", "Leads"], ["Clicks", "Leads", "Conversions"]
    ):
        lines.append(f"{b} above {a} where both observed: {(df[b] > df[a]).sum()}.")
    lines.append(
        "Keep extreme values because high volume is plausible. Negative ROI is a loss. Preserve nulls for available-case summaries and use only development data to learn replacements for predictors. No target filling."
    )
    lines.append("## Cost convention")
    for name, cost in [
        ("Total", df.Acquisition_Cost),
        ("Per lead", df.Acquisition_Cost * df.Leads),
        ("Per conversion", df.Spend),
    ]:
        roi = df.Revenue / cost.where(cost > 0) - 1
        error = (roi - df.ROI).abs().dropna()
        pct = (100 * roi - df.ROI).abs().mean()
        lines.append(
            f"**{name}** paired n={len(error):,}, fraction MAE {error.mean():.6f}, within 0.005 {error.le(0.005).mean():.2%}, percent-scale MAE {pct:.4f}. Positive {roi.gt(0).sum():,} of {roi.count():,}."
        )
    lines.append(
        f"GUVI describes run cost broadly. Per-conversion cost fits the recorded fractional ROI to near two-decimal precision. Rounded unit costs can amplify errors for small denominators. Original ROI stays intact. Sign differences on paired rows {((df.ROI.gt(0) != df.Validated_ROI.gt(0)) & df.ROI.notna() & df.Validated_ROI.notna()).sum()}. Break-even is class 0. Missing revenue, conversions or cost prevents validation even when recorded ROI exists."
    )
    section(
        "Revenue per conversion (diagnostic only)",
        (df.Revenue / df.Conversions.where(df.Conversions > 0)).describe(),
    )
    section("Eligible labels", df.Profit_Flag.value_counts(dropna=False))
    lines.append(
        "Revenue, per-conversion revenue, ROI, surplus, labels and ID cannot enter X. Similar brand means invite a pooled model with brand as a category. This is scenario estimation after funnel activity."
    )
    (ROOT / "reports/data_quality_report.md").write_text(
        "\n\n".join(lines), encoding="utf8"
    )
