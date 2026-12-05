# TITAN AI — Financial Fraud & Risk Intelligence

**Developed by Deepak Kumar**

TITAN AI is a portfolio research platform for transaction fraud scoring, risk analytics and model evaluation. It ships with a reproducible, entirely synthetic transaction dataset (120,000 rows), an interactive web console, a FastAPI inference service and a classical ML training pipeline.

> **Important:** This is an educational prototype, not a bank-grade fraud control. Data is synthetic. Scores are not proof of fraud, and the demo is not approved for credit decisions or real-money transactions.

## Architecture

CSV research corpus → pandas data preparation → sklearn preprocessing + HistGradientBoosting model → FastAPI scoring/summary endpoints → responsive HTML/CSS/JS console. Optional TensorFlow LSTM, PyTorch autoencoder and NLP sentiment baselines are provided as extension modules.

## Quick start (Windows PowerShell)

```powershell
cd "C:\path\to\TITAN-AI"
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python scripts/train_model.py
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000. API docs: http://127.0.0.1:8000/docs. Health: `/health`.

## Linux / WSL

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python scripts/train_model.py
uvicorn app.main:app --reload
```

## Dataset

`data/raw/transactions.csv` contains 120,000 deterministic synthetic rows with transaction amount, channel, merchant category, account/device age, velocity, distance, failed logins, international flag and fraud label. The dataset is intentionally realistic enough for pipeline practice but does not represent real customers or a real bank.

## Skill map

- Python, pandas, NumPy, SQL: data pipeline and relational schema (`database/schema.sql`).
- Statistics, probability, SciPy: risk statistics and validation; use `statistics/risk_statistics.py`.
- scikit-learn: reproducible fraud classification and metrics (`app/services/model.py`).
- TensorFlow / PyTorch: optional sequence forecasting and autoencoder extension modules. Install the framework separately for your hardware.
- NLP: TF-IDF sentiment baseline for financial text (`nlp/`).
- HTML/CSS/JavaScript: responsive console (`app/static/`).
- Flask/FastAPI: FastAPI is the running inference service; Flask integration is an optional extension, not a second duplicated server.
- Matplotlib/Seaborn: notebook/analysis dependencies; add plots in `notebooks/`.
- Power BI/Tableau: documented dashboard build instructions and source dataset in `visualization/`; native PBIX/TWB files must be created in their respective desktop tools.
- Docker/AWS: Docker Compose and an AWS deployment blueprint. AWS resources are not provisioned automatically.

## Train and evaluate

```bash
python scripts/train_model.py
python scripts/data_profile.py
pytest -q
```

The training script writes metrics to `data/processed/metrics.json` and a local model artifact to `data/processed/fraud_model.joblib` (ignored by Git). Metrics are computed on a stratified holdout split. Because the dataset is synthetic, do not present these metrics as evidence of real-world performance.

## API example

`POST /api/score` JSON: `{"amount":1250,"device_age_days":12,"account_age_days":180,"transactions_24h":7,"distance_from_home_km":240,"failed_logins_24h":2,"is_international":1,"merchant_category":"electronics","channel":"ecommerce"}`

## Security and responsible use

Do not upload real card numbers, credentials, bank statements or personally identifiable information. Do not use the demo score to block customers or make lending decisions. A production system needs representative legally obtained data, independent validation, calibration, fairness testing, human review, drift monitoring, access controls, audit logs and regulatory review.

## License

MIT — see `LICENSE`.
