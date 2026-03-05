# 🩺 Diabetes Prediction using Machine Learning

## 📌 Project Overview

This project implements a **Machine Learning based Diabetes Prediction System** using the **PIMA Indians Diabetes Dataset**.
The goal of the system is to predict whether a person is **diabetic or non-diabetic** based on several medical attributes.

The model is trained using a **Support Vector Machine (SVM) classifier with a linear kernel**, along with **feature standardization using StandardScaler**.

The trained model and preprocessing pipeline are serialized using **Pickle**, allowing efficient reuse for predictions in both a **command-line prediction script** and a **Streamlit web application**.

---

## 🚀 Features

* Data preprocessing and feature scaling
* Machine Learning model training using **Support Vector Machine (SVM)**
* Model performance evaluation
* Model serialization using **Pickle (.pkl)**
* Command-line prediction script
* Interactive **Streamlit web application**
* Clean modular project structure
* Reproducible environment using `requirements.txt`

---

## 🧠 Machine Learning Pipeline

Dataset
↓
Data Preprocessing
↓
Feature Scaling (StandardScaler)
↓
Train-Test Split
↓
Model Training (SVM Classifier)
↓
Model Evaluation
↓
Model Serialization (.pkl)
↓
Prediction (CLI / Streamlit App)

---

## 📊 Dataset

Dataset used: **PIMA Indians Diabetes Dataset**

Features used for prediction:

* Pregnancies
* Glucose
* BloodPressure
* SkinThickness
* Insulin
* BMI
* DiabetesPedigreeFunction
* Age

Target variable:

* **Outcome**

  * 0 → Non-Diabetic
  * 1 → Diabetic

---

## ⚙️ Machine Learning Algorithm

The model uses the **Support Vector Machine (SVM) algorithm with a linear kernel**.

Why SVM?

* Effective for classification problems
* Works well with high-dimensional data
* Robust to overfitting when properly regularized

Model configuration:

* Algorithm: **Support Vector Machine**
* Kernel: **Linear**
* Library: **Scikit-Learn**

---

## 📂 Project Structure

```
Diabetes-Prediction-ML
│
├── dataset
│   └── diabetes.csv
│
├── models
│   ├── diabetes_model.pkl
│   └── scaler.pkl
│
├── notebook
│   └── Diabetes_Prediction_ML.ipynb
│
├── src
│   ├── train_model.py
│   ├── predict.py
│   └── app.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🏋️ Model Training

To train the model:

```bash
python src/train_model.py
```

This will:

* Train the SVM classifier
* Fit the StandardScaler
* Save the trained model and scaler to:

```
models/
├── diabetes_model.pkl
└── scaler.pkl
```

---

## 🔍 Running Predictions (CLI)

Run the prediction script:

```bash
python src/predict.py
```

This script loads the saved model and scaler to make predictions.

---

## 🌐 Running the Web Application

Start the Streamlit app:

```bash
streamlit run src/app.py
```

The app will open in your browser:

```
http://localhost:8501
```

Users can input medical parameters to predict whether a person is diabetic.

---

## 📈 Model Performance

Evaluation metrics:

* Training Accuracy: **~78%**
* Test Accuracy: **~77%**

These results indicate that the model generalizes reasonably well on unseen data.

---

## 🛠 Technologies Used

* Python
* NumPy
* Pandas
* Scikit-Learn
* Streamlit
* Pickle

---

## 📌 Future Improvements

Possible enhancements for this project:

* Hyperparameter tuning for improved accuracy
* Cross-validation
* Model comparison with other algorithms
* Docker containerization
* REST API deployment using FastAPI
* Cloud deployment

---

## 👨‍💻 Author

**Meet Gupta**

B.Tech AI & ML (Honors in Data Science)
Mumbai University

Interests:

* Machine Learning
* Artificial Intelligence
* Cloud Computing
* Blockchain
