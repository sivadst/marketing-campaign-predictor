# Running Campaign Intelligence

## Local demonstration

From the root use the README PowerShell commands with Python 3.11.9. In a prepared environment run `python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8517`. Open http://127.0.0.1:8517. Select Performance predictor, Load realistic example and Predict. The example uses rounded development medians. A new run needs no training. Restart the server after replacing the fitted files.

## Streamlit Community Cloud

1. Confirm permission to host code and fitted artifacts. Make the reviewed branch available to the authorized GitHub account. Never upload the private submission ZIP, raw data, generated rows or secrets to Git.
2. In Community Cloud create an app from sivadst/marketing-campaign-predictor, branch feature/guvi-complete-rebuild, entry app.py. Select Python 3.11 and restrict access to authorized viewers. Runtime pins are in requirements.txt.
3. The predictor and model comparison use three local resources, the revenue and profit pipelines and JSON metadata. Keep the supplementary ROI model for reproducibility. Never load an untrusted Joblib file.
4. Data views request engineered_campaign_data.csv when the local file is absent. Upload only if hosting is permitted. The upload belongs to the current session. Otherwise demonstrate the analytics locally. No row-level data is included in Git.
5. Check all five views, example prediction, invalid funnel, filters, a zero-result selection and the displayed metrics against model_metadata.json. Record a live URL only after verifying it.

If packages disagree, rebuild in a clean 3.11 environment using pinned versions. If metadata or pipelines are missing, run preprocessing and training together before restarting. Local execution was tested. Remote service access and deployment remain unverified.
