from flask import Flask, render_template, request, jsonify
import pandas as pd
import pickle

app = Flask(__name__)

car = pd.read_csv("./Dataset/clean_car.csv")

with open("LinearRegression.pkl", "rb") as file:
    model = pickle.load(file)


@app.route("/")
def index():

    companies = sorted(car["company"].unique())
    years = sorted(car["year"].unique(), reverse=True)
    fuel_type = car["fuel_type"].unique()

    car_data = (
        car[["company", "name"]]
        .drop_duplicates()
        .to_dict(orient="records")
    )

    return render_template(
        "index.html",
        companies=companies,
        year=years,
        fuel_type=fuel_type,
        car_data=car_data
    )


@app.route("/predict", methods=["POST"])
def predict():

    company = request.form.get("company")
    car_name = request.form.get("car_model")
    year = request.form.get("year")
    fuel = request.form.get("fuel")
    kms = request.form.get("kms")


    input_data = pd.DataFrame(
        [[car_name, company, year, kms, fuel]],
        columns=[
            "name",
            "company",
            "year",
            "kms_driven",
            "fuel_type"
        ]
    )


    prediction = model.predict(input_data)
    price = max(0, round(float(prediction[0]), 2))
    return jsonify({
        "price": price
    })


if __name__ == "__main__":
    app.run(debug=True)