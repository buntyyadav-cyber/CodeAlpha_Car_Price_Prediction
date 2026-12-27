# 🚗 Car Price Prediction System

### CodeAlpha Data Science Internship – Task 3

A Machine Learning-based web application that predicts the estimated selling price of a used car based on its age, present price, kilometres driven, fuel type, seller type, transmission, and previous owners.

---

## 📌 Project Overview

The Car Price Prediction System is developed using Python and Machine Learning.

The project uses a Random Forest Regression algorithm to estimate the selling price of used cars based on historical car data.

A Flask-based web application provides a user-friendly interface where users can enter car details and receive an estimated selling price.

## 🎯 Objectives

- Predict the selling price of used cars.
- Understand the factors affecting car prices.
- Apply Machine Learning regression techniques.
- Develop a web application using Flask.
- Display predictions through an interactive interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning model |
| Random Forest Regressor | Price prediction |
| Joblib | Saving and loading the trained model |
| Flask | Backend web framework |
| HTML5 | Webpage structure |
| CSS3 | Website styling |
| VS Code | Development environment |

## 📂 Project Structure

```text
CodeAlpha_Car_Price_Prediction_Analysis/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
│
├── data/
│   └── car_data.csv
│
├── models/
│   └── car_price_model.joblib
│
├── outputs/
│   └── model_metrics.txt
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   └── style.css
│
└── .gitignore
```

## 📊 Dataset Information

The project uses a used-car dataset containing information about different vehicles.

### Dataset Features

| Feature | Description |
|---|---|
| Car_Name | Name of the car |
| Year | Manufacturing year |
| Selling_Price | Actual selling price |
| Present_Price | Current showroom price |
| Kms_Driven | Distance travelled |
| Fuel_Type | Petrol, Diesel, or CNG |
| Seller_Type | Dealer or Individual |
| Transmission | Manual or Automatic |
| Owner | Number of previous owners |

**Target Variable:** Selling_Price

**Note:** The dataset is used for educational and machine learning purposes.

## ⚙️ Machine Learning Workflow

1. Import the required Python libraries.
2. Load the car dataset using Pandas.
3. Perform data cleaning and preprocessing.
4. Calculate car age from the manufacturing year.
5. Separate input features and target variable.
6. Encode categorical features.
7. Split the dataset into training and testing sets.
8. Train a Random Forest Regression model.
9. Evaluate model performance.
10. Save the trained model using Joblib.

## 🧠 Algorithm Used

### Random Forest Regression

Random Forest Regression is an ensemble machine learning algorithm that combines multiple decision trees to predict continuous numerical values.

**Advantages:**
- Handles numerical and categorical features after preprocessing.
- Captures nonlinear relationships.
- Reduces overfitting compared with a single decision tree.
- Provides reliable predictions on many tabular datasets.

## 🌐 Web Application

The project uses Flask to connect the trained machine learning model with a web interface.

### Application Workflow

```text
       User
         |
         v
  Enter Car Details
         |
         v
    Flask Application
         |
         v
   Input Preprocessing
         |
         v
  Trained ML Model
         |
         v
   Price Prediction
         |
         v
   Result Webpage
```

### Input Parameters

- Car Name
- Car Age
- Present Price
- Kilometres Driven
- Fuel Type
- Seller Type
- Transmission
- Previous Owners

### Output

The application displays the estimated selling price of the selected car in lakhs.

## 💻 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/buntyyadav-cyber/CodeAlpha_Car_Price_Prediction.git
```

### Step 2: Open the Project Folder

```bash
cd CodeAlpha_Car_Price_Prediction
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Train the Machine Learning Model

```bash
python train_model.py
```

### Step 7: Run the Flask Application

```bash
python app.py
```

### Step 8: Open the Website

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 📈 Model Evaluation

The model is evaluated using the following regression metrics:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

Actual performance values are generated after running `train_model.py` and saved in:

```text
outputs/model_metrics.txt
```

## 🚀 Future Improvements

- Add more vehicle-related features.
- Use a larger and more diverse dataset.
- Compare multiple regression algorithms.
- Improve model accuracy through hyperparameter tuning.
- Deploy the application online.
- Add interactive data visualizations.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Data preprocessing and exploratory data analysis.
- Machine Learning regression.
- Random Forest algorithm.
- Model training and evaluation.
- Saving models using Joblib.
- Developing web applications using Flask.
- Integrating Machine Learning with HTML and CSS.

## 👨‍💻 Author

**Bunty Yadav**

B.Tech – Computer Science and Engineering (AIML)

Galgotias University

**GitHub:** https://github.com/buntyyadav-cyber

## 🏢 Internship

**CodeAlpha – Data Science Internship**

**Project:** Car Price Prediction

**Task:** Task 3

---

⭐ If you find this project useful, consider giving the repository a star.

*This project is developed for educational and internship purposes.*