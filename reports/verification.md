# Local verification record

Tested on Windows with Python 3.11.9 on 23 December 2026. Commands are in README.md.

- Created a second clean virtual environment from requirements-dev.txt and ran pip check. Rebuilt the data and models from copied originals in an isolated working folder. Re-executed EDA and regenerated four Markdown reports.
- Compared JSON metadata from both training runs. Only revenue MSE differed in floating point rounding (56,484,878,308.788605 versus 56,484,878,308.78861). All displayed scores and selected estimators agreed.
- Final pytest result was 9 passed. Two preprocessing tests, two feature tests, two model tests and three Streamlit tests. The model check replays the reserved test rows for verification without changing model selection.
- Ruff check passed for app.py, src and tests. Chrome exercised the running local app on port 8517. The overview and example prediction captures are in assets/screenshots. AppTest also exercised every view and an authorized CSV upload when local data was unavailable.
- Desktop PowerPoint rendered all 10 slides. A low-contrast automatic chart title was removed and the slide was rendered again. The PDF was checked at five pages. Speaker notes are embedded and separately available.
- The ZIP contains the Git project files plus only the three originals and two processed CSVs. The original files match the supplied Downloads copies byte for byte. The archive excludes environments, Git internals and scratch files.
- No external deployment, public dataset release, merge or grade is claimed. These checks establish local reproducibility on the supplied records.
