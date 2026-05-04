from flask import Flask, request, jsonify
import mlflow.sklearn
import mlflow
import os

app = Flask(__name__)
model = None

def get_model():
    global model
    if model is None:
        uri = os.getenv("MODEL_URI")
        if not uri:
            runs = mlflow.search_runs(experiment_names=["iris"], order_by=["start_time DESC"])
            if runs.empty:
                raise RuntimeError("No MLflow runs found. Run the training pipeline first.")
            row = runs.iloc[0]
            uri = f"runs:/{row['run_id']}/model"
        model = mlflow.sklearn.load_model(uri)
    return model

@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/predict", methods=["POST"])
def predict():
    features = request.json["features"]
    pred = get_model().predict([features])
    return jsonify({"prediction": int(pred[0])})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
