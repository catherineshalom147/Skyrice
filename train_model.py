"""Generate a synthetic dataset and train a beginner-friendly classifier."""
from pathlib import Path
import json

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
MODEL_DIR = ROOT / "models"
DATA_DIR.mkdir(exist_ok=True)
MODEL_DIR.mkdir(exist_ok=True)

FEATURES = ["temperature_c", "humidity_pct", "light_lux", "mist_level"]


def label_conditions(temp, humidity, light, mist):
    """Illustrative labels only; replace with crop-specific expert labels."""
    score = 0
    if 18 <= temp <= 28:
        score += 1
    if 50 <= humidity <= 75:
        score += 1
    if 8000 <= light <= 18000:
        score += 1
    if 30 <= mist <= 70:
        score += 1

    if score >= 4:
        return "Favourable"
    if score >= 2:
        return "Needs Attention"
    return "Poor"


def make_dataset(n_rows=1500, seed=42):
    rng = np.random.default_rng(seed)
    temperature = rng.uniform(10, 38, n_rows).round(1)
    humidity = rng.uniform(25, 95, n_rows).round(1)
    light = rng.uniform(1000, 25000, n_rows).round(0)
    mist = rng.uniform(0, 100, n_rows).round(1)

    frame = pd.DataFrame({
        "temperature_c": temperature,
        "humidity_pct": humidity,
        "light_lux": light,
        "mist_level": mist,
    })
    frame["condition"] = [
        label_conditions(t, h, l, m)
        for t, h, l, m in zip(temperature, humidity, light, mist)
    ]
    return frame


def main():
    data = make_dataset()
    data_path = DATA_DIR / "synthetic_crop_data.csv"
    data.to_csv(data_path, index=False)

    X = data[FEATURES]
    y = data["condition"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=150, max_depth=8, random_state=42, class_weight="balanced"
    )
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    report = classification_report(y_test, predictions, output_dict=True, zero_division=0)

    joblib.dump(model, MODEL_DIR / "crop_condition_model.pkl")
    metrics = {
        "accuracy": round(float(accuracy), 4),
        "test_rows": int(len(X_test)),
        "training_rows": int(len(X_train)),
        "features": FEATURES,
        "target_classes": sorted(y.unique().tolist()),
        "note": "Metrics measure performance on synthetic data only, not real crop outcomes."
    }
    (MODEL_DIR / "model_metrics.json").write_text(json.dumps(metrics, indent=2))
    print(f"Dataset saved: {data_path}")
    print(f"Model saved: {MODEL_DIR / 'crop_condition_model.pkl'}")
    print(f"Synthetic test accuracy: {accuracy:.3f}")
    print(classification_report(y_test, predictions, zero_division=0))
    print("Reminder: this is a synthetic learning prototype, not an agronomic recommendation system.")


if __name__ == "__main__":
    main()
