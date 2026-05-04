import json, os
from datetime import datetime

LOG_FILE = "data/predictions.jsonl"

def log_prediction(features, prediction):
    os.makedirs("data", exist_ok=True)
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps({"features": features, "prediction": prediction, "ts": str(datetime.now())}) + "\n")

def check_drift():
    if not os.path.exists(LOG_FILE):
        print("No predictions logged yet.")
        return
    preds = [json.loads(l)["prediction"] for l in open(LOG_FILE)]
    if len(preds) < 10:
        print(f"Only {len(preds)} predictions — need >=10 to check drift.")
        return
    recent = preds[-100:]
    dist = {c: recent.count(c) / len(recent) for c in set(recent)}
    print(f"Prediction distribution (last {len(recent)}): {dist}")
    for cls, ratio in dist.items():
        if ratio > 0.9:
            print(f"WARNING: Class {cls} dominates at {ratio:.0%} — possible drift!")

if __name__ == "__main__":
    check_drift()
