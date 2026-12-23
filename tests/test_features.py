import numpy as np

from src.analytics import channels, filter_rows
from src.features import INPUTS, create_features
from src.preprocess import read_processed


def test_targets_and_channels():
    data = read_processed().head(4).copy()
    data["Revenue"] = [100, 200, 300, np.nan]
    data["Conversions"] = [10, 10, 0, 10]
    data["Acquisition_Cost"] = 10
    result = create_features(data)
    assert result.Validated_ROI.iloc[:2].tolist() == [0, 1]
    assert result.Profit_Flag.iloc[:2].tolist() == [0, 1]
    assert result.Profit_Flag.iloc[2:].isna().all()
    assert result.Via_WhatsApp.iloc[0] == result.Via_YouTube.iloc[0] == 1
    assert result.Via_Email.iloc[0] == 0
    assert not set(INPUTS) & {
        "ROI",
        "Profit_Flag",
        "Revenue",
        "Campaign_ID",
        "Validated_ROI",
        "Spend",
    }


def test_allocation_and_filter():
    data = read_processed()
    assert np.isclose(
        channels(data).allocated.sum(),
        data.loc[data.Channel_Used.notna(), "Revenue"].sum(),
    )
    one = filter_rows(data, {"Brand": "Nykaa"}, "YouTube", [data.Date.iloc[0]] * 2)
    assert len(one) > 0 and one.Via_YouTube.eq(1).all()
    assert one.Brand.eq("Nykaa").all() and one.Date.eq(data.Date.iloc[0]).all()
