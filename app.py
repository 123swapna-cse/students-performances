import streamlit as st
import pandas as pd
import pickle

# Load the saved model and encoder
with open("model.pkl", "rb") as file:
    saved = pickle.load(file)

model = saved["model"]
encoder = saved["encoder"]

st.title("Student Performance Prediction")
st.write("Enter the student details to predict the total score.")

# Get student details
gender = st.selectbox("Gender", ["female", "male"])

race = st.selectbox(
    "Race/Ethnicity",
    ["group A", "group B", "group C", "group D", "group E"]
)

education = st.selectbox(
    "Parental Level of Education",
    [
        "bachelor's degree",
        "some college",
        "master's degree",
        "associate's degree",
        "high school",
        "some high school"
    ]
)

lunch = st.selectbox("Lunch", ["standard", "free/reduced"])

preparation = st.selectbox(
    "Test Preparation Course",
    ["none", "completed"]
)

# Prediction button
if st.button("Predict Score"):

    input_data = pd.DataFrame({
        "gender": [gender],
        "race/ethnicity": [race],
        "parental level of education": [education],
        "lunch": [lunch],
        "test preparation course": [preparation]
    })

    encoded_data = encoder.transform(input_data)
    prediction = model.predict(encoded_data)

    st.success(f"Predicted Total Score: {prediction[0]:.2f} / 300")