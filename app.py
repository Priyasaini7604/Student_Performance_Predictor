from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np

app = Flask(__name__)

with open("model/student_model.pkl", "rb") as file:
    model = pickle.load(file)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    studytime = float(data["studytime"])
    absences = float(data["absences"])
    g1 = float(data["G1"])
    g2 = float(data["G2"])

    input_data = np.array([[studytime, absences, g1, g2]])

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        result = "Pass"
        message = "The student is likely to pass."
    else:
        result = "Fail"
        message = "The student may fail and needs improvement."

    return jsonify({
        "result": result,
        "message": message
    })


if __name__ == "__main__":
    app.run(debug=True)