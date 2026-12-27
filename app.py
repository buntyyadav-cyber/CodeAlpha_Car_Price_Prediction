from flask import Flask, render_template, request
import pandas as pd
import joblib
from pathlib import Path

# ==========================================
# 1. PROJECT DIRECTORY
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

# ==========================================
# 2. FLASK APPLICATION
# ==========================================

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static")
)

print("RUNNING APP:", __file__)
print("TEMPLATE DIRECTORY:", app.template_folder)
print("INDEX EXISTS:", (BASE_DIR / "templates" / "index.html").is_file())

# ==========================================
# 3. LOAD TRAINED MACHINE LEARNING MODEL
# ==========================================

MODEL_PATH = BASE_DIR / "models" / "car_price_model.joblib"
DATA_PATH = BASE_DIR / "data" / "car_data.csv"

model = joblib.load(MODEL_PATH)

# Load dataset to get available car names
df = pd.read_csv(DATA_PATH)

car_names = sorted(df["Car_Name"].dropna().unique().tolist())

# ==========================================
# 4. HOME PAGE
# ==========================================

@app.route("/")
def home():
    return render_template(
        "index.html",
        car_names=car_names
    )

# ==========================================
# 5. CAR PRICE PREDICTION
# ==========================================

@app.route("/predict", methods=["POST"])
def predict():

    try:
        car_name = request.form["car_name"]
        car_age = float(request.form["car_age"])
        present_price = float(request.form["present_price"])
        kms_driven = float(request.form["kms_driven"])
        fuel_type = request.form["fuel_type"]
        seller_type = request.form["seller_type"]
        transmission = request.form["transmission"]
        owner = int(request.form["owner"])

        # Prepare input using the same feature names
        # and order used during model training.
        input_data = pd.DataFrame([{
            "Car_Name": car_name,
            "Car_Age": car_age,
            "Present_Price": present_price,
            "Kms_Driven": kms_driven,
            "Fuel_Type": fuel_type,
            "Seller_Type": seller_type,
            "Transmission": transmission,
            "Owner": owner
        }])

        # Predict selling price
        predicted_price = model.predict(input_data)[0]

        return render_template(
            "result.html",
            car_name=car_name,
            price=round(float(predicted_price), 2)
        )

    except Exception as e:
        return f"Prediction Error: {str(e)}", 400

# ==========================================
# 6. RUN FLASK APPLICATION
# ==========================================

if __name__ == "__main__":
    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )