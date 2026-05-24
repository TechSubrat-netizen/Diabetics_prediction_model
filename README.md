# 🩺 Diabetes Prediction App

A Machine Learning based Diabetes Prediction Web App built using Streamlit and Scikit-learn.

The application predicts whether a patient is diabetic or not based on medical input features.

---

# 🚀 Features

- User-friendly Streamlit UI
- Manual patient data entry
- Input validation
- StandardScaler integration
- Machine Learning prediction
- Confidence score display

---

# 📊 Input Features

The model uses the following medical attributes:

- Pregnancies
- Glucose
- Blood Pressure
- Skin Thickness
- Insulin
- BMI
- Diabetes Pedigree Function
- Age

---

# 🛠️ Technologies Used

- Python
- Streamlit
- Scikit-learn
- Pandas
- Joblib

---

# 📁 Project Structure

```bash
├── app.py
├── diabetics_prediction.pkl
├── scaler.pkl
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone <your-github-repo-link>
```

## 2. Navigate to Project Folder

```bash
cd diabetes-prediction-app
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

---

# 🧠 Machine Learning Model

The project uses:

- K-Nearest Neighbors (KNN)
- StandardScaler for feature scaling
- Cross Validation for finding optimal K value

---

# 📈 Model Accuracy

Model accuracy achieved approximately:

```bash
77%
```

---

# 📷 Application Preview

The app allows users to enter medical details manually and predicts whether the patient is diabetic or not.

---

# 📄 License

This project is licensed under the MIT License.

Copyright (c) 2026 Subrat Sahoo