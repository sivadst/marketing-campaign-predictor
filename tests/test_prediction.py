import joblib
import numpy as np
import pytest

from src.features import INPUTS
from src.predict import load_models, predict_campaign
from src.preprocess import ROOT, read_processed
from src.train import evaluate, split_data


def test_holdout_replay():
    info, revenue, profit = load_models()
    dev, test = split_data(read_processed())
    assert dev.index.intersection(test.index).empty
    assert set(dev.Campaign_ID.dropna()).isdisjoint(test.Campaign_ID.dropna())
    roi = joblib.load(ROOT / "models/roi_model.joblib")
    for name, target, model in [
        ("profit", "Profit_Flag", profit),
        ("revenue", "Revenue", revenue),
        ("roi", "Validated_ROI", roi),
    ]:
        data = test.dropna(subset=[target])
        y = data[target].astype(int if name == "profit" else float)
        result = evaluate(y, model.predict(data[INPUTS]), name == "profit")
        saved = info[name]
        assert saved["selected"] == type(model["model"]).__name__
        assert len(saved["cv"]) == 4
        assert max(row["validation"] for row in saved["cv"]) == next(
            row["validation"]
            for row in saved["cv"]
            if row["model"] == saved["selected"]
        )
        if name == "profit":
            assert saved["classes"]["0"] == 34293
            assert saved["test"]["matrix"] == result["matrix"]
            keys = [
                "accuracy",
                "balanced",
                "minority_recall",
                "precision",
                "recall",
                "F1",
            ]
        else:
            keys = ["MAE", "MSE", "RMSE", "R2"]
        for k in keys:
            assert np.isclose(saved["test"][k], result[k])


def test_reload_and_unknown():
    row = read_processed().dropna().iloc[0].to_dict()
    row["Brand"] = "Unseen"
    result = predict_campaign(row, load_models())
    assert isinstance(result["profit"], int)
    assert isinstance(result["revenue"], float)
    assert np.isclose(result["roi"], result["surplus"] / result["spend"])
    row["Acquisition_Cost"] = 0
    with pytest.raises(ValueError):
        predict_campaign(row, load_models())
