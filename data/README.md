# Campaign files

Use only the [GUVI source folder](https://drive.google.com/drive/folders/1hZBFlErfcTQ5G8o9TmrMk1ZJl5ZpeEkV?usp=sharing) or the supplied copies. Preserve the original filenames in raw/. Each CSV has 55,555 campaigns and 16 fields. Monetary units are unspecified.

- nykaa_campaign_data_with_nulls.csv
- purplle_campaign_data_with_nulls.csv
- tira_campaign_data_with_nulls.csv

From the repository root, run `python -m src.preprocess`. The processed folder receives cleaned_campaign_data.csv with brand and typed fields and engineered_campaign_data.csv with channel flags, cost inverse, inferred spend, validated ROI and nullable Profit_Flag. Blank cells remain unknown. The notebook and tests require the three originals.

Raw and row-level processed files are private submission materials excluded from Git. The code license does not grant data redistribution rights. Keep the submission ZIP private.
