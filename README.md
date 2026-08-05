# 💳 AI-Powered Financial Fraud Detection System

An AI-based web application that detects fraudulent credit card transactions using Machine Learning. The project is built with **Python**, **Scikit-Learn**, and **Streamlit**, providing both **Single Transaction Prediction** and **Bulk CSV Prediction** through an interactive dashboard.

---

# 📌 Features

- 🏠 Interactive Dashboard
- 📊 Model Performance Visualization
- 💳 Single Transaction Prediction
- 📂 Bulk CSV Fraud Detection
- 📈 Dataset Distribution Charts
- 📥 Download Prediction Results
- ⚡ Fast Prediction using Random Forest Classifier

---

# 🛠 Tech Stack

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-Learn
- Matplotlib
- Seaborn
- Joblib

---

# 📁 Project Structure

```
Financial_project/
│
├── dashboard/
│   └── app_fixed.py
│
├── data/
│   ├── raw/
│   │   └── creditcard.csv
│   │
│   └── processed/
│       ├── cleaned_creditcard.csv
│       ├── train.csv
│       └── test.csv
│
├── models/
│   ├── fraud_model.pkl
│   └── scaler.pkl
│
├── notebooks/
│   ├── 01_EDA.ipynb
│   ├── 02_Preprocessing.ipynb
│   ├── 03_Model_Training.ipynb
│   └── 04_Model_Comparison.ipynb
│
├── reports/
│   ├── Final_Report.docx
│   ├── Presentation.pptx
│   └── model_comparison.csv
│
├── requirements.txt
└── README.md
```

---

# 📊 Machine Learning Workflow

```
Credit Card Dataset
        │
        ▼
Data Cleaning
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Feature Scaling
        │
        ▼
Train/Test Split
        │
        ▼
Random Forest Classifier
        │
        ▼
Model Evaluation
        │
        ▼
Fraud Prediction Dashboard
```

---

# 📈 Model Performance

| Metric | Score |
|--------|-------|
| Accuracy | 99.95% |
| Precision | 91.14% |
| Recall | 75.79% |
| F1 Score | 82.76% |

**Best Model:** Random Forest Classifier

---



# 📂 Dataset

This project uses the **Credit Card Fraud Detection Dataset** from Kaggle.

**Dataset Link:**
https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

> Note:
> The dataset is not included in this repository because GitHub has a 100 MB file size limit.
> Please download the dataset from Kaggle and place it in the following directory:

```
data/raw/creditcard.csv
```

Features:

- Time
- V1 to V28
- Amount

Target:

- Class
  - 0 = Normal Transaction
  - 1 = Fraudulent Transaction

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/your-username/AI-Financial-Fraud-Detection.git
```

Move into the project folder

```bash
cd AI-Financial-Fraud-Detection
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the Streamlit application

```bash
python -m streamlit run dashboard/app_fixed.py
```

---

# 💻 Dashboard Pages

## 🏠 Home

- Project Overview
- Technologies Used
- Dataset Distribution
- Model Accuracy

---

## 📊 Model Information

- Accuracy
- Precision
- Recall
- F1 Score
- Performance Chart

---

## 📂 CSV Prediction

Upload a CSV file containing transaction records.

The system:

- Reads the dataset
- Removes the target column (if present)
- Applies feature scaling
- Predicts fraudulent transactions
- Displays results
- Allows downloading the prediction file

---

## 💳 Single Prediction

Predict a single transaction using manually entered transaction details.

---

# 📸 Screenshots

### Home Page

- Dashboard Overview

### Model Information

- Performance Metrics

### CSV Prediction

- Upload CSV
- Fraud Detection Results

### Single Prediction

- Manual Prediction Interface

---

# 📌 Future Improvements

- Deep Learning Model
- XGBoost Integration
- Real-Time Fraud Detection
- REST API Deployment
- User Authentication
- Database Integration
- Cloud Deployment
- Live Banking Transaction Support

---

# 📄 Requirements

Install all dependencies using:

```bash
pip install -r requirements.txt
```

Example libraries:

```
streamlit
pandas
numpy
scikit-learn
matplotlib
seaborn
joblib
```

---

## 👨‍💻 Author

**Adarsh Verma**

- GitHub: https://github.com/A-coder777
- LinkedIn: https://www.linkedin.com/in/adarshverma777?utm_source=share_via&utm_content=profile&utm_medium=member_android

---

# ⭐ If you like this project

Please consider giving it a ⭐ on GitHub.

---

# 📜 License

This project is developed for educational and research purposes.