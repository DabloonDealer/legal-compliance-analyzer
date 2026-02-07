# Legal Compliance Analyzer

A Flask web application that analyzes uploaded `.docx` documents for compliance insights using an ML model.

## Features
- Upload `.docx` files through a web interface
- Extracts text from documents
- Runs compliance analysis via the `ml_model` BART-based pipeline
- Returns results on the same page

## Requirements
- Python 3.9+ recommended
- Dependencies listed in `requirements.txt`

## Setup
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run
```powershell
python run.py
```
Open `http://127.0.0.1:5000` in your browser.

## Usage
1. Open the app in your browser.
2. Upload a `.docx` document.
3. Review the compliance analysis results displayed on the page.

## Project Structure
- `app.py` - Flask routes and analysis workflow
- `run.py` - App entrypoint
- `ml_model/` - ML model and analysis logic
- `templates/` and `static/` - UI assets

## Notes
- Only `.docx` files are accepted.
- Logs are written to `app.log`.
