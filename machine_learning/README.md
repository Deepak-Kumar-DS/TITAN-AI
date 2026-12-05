# Classical ML
The baseline production pipeline is implemented in `app/services/model.py` using preprocessing, one-hot encoding and HistGradientBoostingClassifier. Run `python scripts/train_model.py`. Metrics are saved to `data/processed/metrics.json`. Threshold 0.35 is a demonstration operating point, not a universal business threshold.
