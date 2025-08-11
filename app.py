from flask import Flask, request, jsonify, render_template
import joblib, json

app = Flask(__name__, template_folder="templates")

# Load artifacts
model = joblib.load("best_model.joblib")
with open("labels.json") as f:
    label_map = json.load(f)   # {'0': 'ham', '1': 'spam'}

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/predict")
def predict():
    data = request.get_json(force=True) or {}
    texts = data.get("texts", [])
    if not isinstance(texts, list) or not all(isinstance(t, str) for t in texts):
        return jsonify({"error": "`texts` must be a list of strings"}), 400

    preds = model.predict(texts).tolist()
    labels = [label_map.get(str(p), str(p)) for p in preds]
    results = [{"text": t, "label": lbl} for t, lbl in zip(texts, labels)]
    return jsonify({"results": results})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
