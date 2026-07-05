from flask import Flask, render_template, request, jsonify
from predict import predict_disease

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    image = request.files["image"]
    result = predict_disease(image)
    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True)