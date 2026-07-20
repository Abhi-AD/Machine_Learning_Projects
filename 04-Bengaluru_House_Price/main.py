from flask import Flask, render_template, request
import pandas as pd
import pickle

app = Flask(__name__)
data = pd.read_csv("./Dataset/cleaned_data.csv")
pipe = pickle.load(open("RidgeModel.pkl", "rb"))


@app.route("/")
def index():
    locations = sorted(data["location"].unique())
    return render_template("index.html", locations=locations)


@app.route("/predict", methods=["POST"])
def predict():
    location = request.form.get("location")
    bhk = request.form.get("bhk")
    bath = request.form.get("bath")
    sqft = request.form.get("sqft")
    print(location, sqft, bath, bhk)
    input = pd.DataFrame(
        [[location, sqft, bath, bhk]], columns=["location", "total_sqft", "bath", "bhk"]
    )
    prediction = pipe.predict(input)[0]
    prediction = abs(prediction)
    return str(round(prediction, 2))


if __name__ == "__main__":
    app.run(debug=True, port=5001)
