from streamlit.testing.v1 import AppTest

from src.predict import load_models


def test_pages_and_filters():
    app = AppTest.from_file("../app.py", default_timeout=90).run()
    assert not app.exception and len(app.metric) == 6
    assert len(app.get("plotly_chart")) == 2
    menu = app.radio[0].options
    app.radio[0].set_value(menu[1]).run()
    assert len(app.selectbox) == 6
    for box in app.selectbox:
        box.select(box.options[1])
    app.run()
    assert not app.exception and not app.error
    date = app.date_input[0].min
    app.date_input[0].set_value((date, date)).run()
    assert app.warning
    app.radio[0].set_value(menu[3]).run()
    assert not app.exception and not app.error
    assert load_models()[0]["revenue"]["selected"] in app.subheader[0].value
    assert len(app.get("plotly_chart")) == 2
    app.radio[0].set_value(menu[4]).run()
    assert not app.exception and not app.error
    assert any("unit cost" in m.value for m in app.markdown)


def test_prediction_form():
    app = AppTest.from_file("../app.py", default_timeout=90).run()
    app.radio[0].set_value("Performance predictor").run()
    app.button[0].click().run()
    assert app.multiselect[0].value == ["Google", "Email"]
    app.button[-1].click().run()
    assert not app.exception and not app.error and len(app.metric) == 4
    app.number_input(key="Conversions").set_value(6000.0)
    app.button[-1].click().run()
    assert app.error
    app.button[1].click().run()
    assert not app.multiselect[0].value and not app.metric
    app.button[-1].click().run()
    assert app.error


def test_private_upload(monkeypatch, tmp_path):
    from src import preprocess

    file = preprocess.DATA / "processed/engineered_campaign_data.csv"
    monkeypatch.setattr(preprocess, "DATA", tmp_path)
    app = AppTest.from_file("../app.py", default_timeout=90).run()
    assert len(app.file_uploader) == 1 and not app.exception
    app.file_uploader[0].upload(file.name, file.read_bytes(), "text/csv").run()
    assert not app.error and not app.exception and len(app.metric) == 6
    assert app.metric[0].value == "166,665"
