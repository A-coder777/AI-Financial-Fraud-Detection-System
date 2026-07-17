import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="AI Financial Fraud Detection System",
    page_icon="💳",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "fraud_model.pkl"
SCALER_PATH = BASE_DIR / "models" / "scaler.pkl"


model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

st.sidebar.title("📌 Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "🏠 Home",
        "📊 Model Information",
        "📂 CSV Prediction",
        "💳 Single Prediction"
    ]
)

if page == "🏠 Home":

    st.title("💳 AI-Powered Financial Fraud Detection System")

    st.markdown("""
    ## Welcome

    This dashboard predicts whether a credit card transaction is **Fraud** or **Normal** using a trained Machine Learning model.

    ### Features

    - 📂 CSV File Prediction
    - 💳 Single Transaction Prediction
    - 📊 Model Performance
    - 🤖 Machine Learning Model
    """)

    st.info("Best Model Used : Random Forest Classifier")

elif page == "📊 Model Information":

    st.title("📊 Model Information")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Accuracy", "99.95%")
        st.metric("Precision", "91.14%")

    with col2:
        st.metric("Recall", "75.79%")
        st.metric("F1 Score", "82.76%")
        result = pd.DataFrame({
        "Metric": ["Accuracy", "Precision", "Recall", "F1 Score"],
        "Score": [99.95, 91.14, 75.79, 82.76]
    })

    fig, ax = plt.subplots(figsize=(8,5))

    sns.barplot(
        data=result,
        x="Metric",
        y="Score",
        hue="Metric",
        palette="viridis",
        legend=False,
        ax=ax
    )

    ax.set_ylim(0, 100)
    ax.set_title("Model Performance")
    ax.set_xlabel("")
    ax.set_ylabel("Score (%)")

    for i, value in enumerate(result["Score"]):
        ax.text(i, value + 1, f"{value:.2f}%", ha="center", fontsize=11)

    st.pyplot(fig)

    st.success("🏆 Best Model : Random Forest Classifier")

elif page == "📂 CSV Prediction":

    st.title("📂 CSV Fraud Detection")

    uploaded_file = st.file_uploader(
        "Upload Credit Card CSV File",
        type=["csv"]
    )

    if uploaded_file is not None:

        df = pd.read_csv(uploaded_file)

        if "Class" in df.columns:
            df = df.drop(columns=["Class"])

        scaled_df = scaler.transform(df)
        prediction = model.predict(scaled_df)
        if st.button("Predict Fraud"):

            scaled_df = scaler.transform(df)

            prediction = model.predict(scaled_df)

            df["Prediction"] = prediction

            df["Prediction"] = df["Prediction"].replace({
                0: "Normal",
                1: "Fraud"
            })

            st.success("Prediction Completed")

            st.dataframe(df.head())

            csv = df.to_csv(index=False)

            st.download_button(
                "Download Prediction CSV",
                csv,
                "prediction.csv",
                "text/csv"
            )
    

    if uploaded_file is not None:

        df = pd.read_csv(uploaded_file)

        st.subheader("Dataset Preview")

        st.dataframe(df.head())

        st.success("CSV Uploaded Successfully")

elif page == "💳 Single Prediction":

    st.title("💳 Single Transaction Prediction")

    amount = st.number_input("Transaction Amount", min_value=0.0)

    time = st.number_input("Transaction Time", min_value=0.0)

    if st.button("Predict Transaction"):

        st.warning(
            "This demo currently accepts only Amount and Time. Full 30-feature prediction will be added next."
        )