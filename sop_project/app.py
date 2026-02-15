from flask import Flask, render_template, request, jsonify
from model_handler import predict_disease

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(force=True)
    message = data.get("message", "")
    result = predict_disease(message)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
