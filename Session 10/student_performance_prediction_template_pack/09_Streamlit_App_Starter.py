"""
Student Performance Prediction Demonstrator — starter template

Before running:
1. Train and evaluate your baseline model in the notebook.
2. Save the fitted preprocessing + model pipeline (recommended) as model.joblib.
3. Update FEATURE_NAMES and the input widgets to match your training features.
4. Install dependencies from requirements.txt and run: streamlit run app.py

Use only approved, anonymised or synthetic data. This app is an educational
demonstrator, not a tool for making high-stakes decisions about students.
"""
import streamlit as st
import pandas as pd
import joblib

MODEL_PATH = "model.joblib"

# TODO: Replace with the exact feature names and order used during training.
FEATURE_NAMES = []

@st.cache_resource
def load_model():
    """Load the already-trained model. Do not train the model inside this app."""
    return joblib.load(MODEL_PATH)

st.set_page_config(page_title="Student Performance Prediction", page_icon="🎓")
st.title("Student Performance Prediction Demonstrator")
st.write("Enter the required inputs to generate a model prediction.")

try:
    model = load_model()
except Exception as exc:
    st.error("The saved model could not be loaded. Check the model file and dependencies.")
    st.stop()

st.subheader("Input features")
# TODO: Replace this example placeholder with appropriate widgets for your features.
# Example:
# attendance = st.number_input("Attendance (%)", min_value=0.0, max_value=100.0)
# study_hours = st.number_input("Study hours per week", min_value=0.0)

with st.form("prediction_form"):
    st.info("Add input widgets that match the model's expected feature columns.")
    submitted = st.form_submit_button("Predict")

if submitted:
    # TODO: Collect widget values into a dictionary using the exact training feature names.
    input_values = {}
    if not FEATURE_NAMES:
        st.warning("Complete FEATURE_NAMES and the input widgets before making predictions.")
    else:
        try:
            input_df = pd.DataFrame([input_values], columns=FEATURE_NAMES)
            prediction = model.predict(input_df)
            st.subheader("Prediction")
            st.write(prediction[0])
            # TODO: Explain the prediction in plain language and include units/classes.
            # For classification, optionally show predict_proba only if supported
            # and explain that probabilities are model estimates, not certainty.
        except Exception:
            st.error("Prediction failed. Check that all required inputs are valid and complete.")
