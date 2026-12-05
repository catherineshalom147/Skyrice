"""Streamlit dashboard for the SkyRice AI prototype."""
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

from sensor_simulator import get_sensor_reading

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "models" / "crop_condition_model.pkl"
METRICS_PATH = ROOT / "models" / "model_metrics.json"

st.set_page_config(page_title="SkyRice AI", page_icon="🌱", layout="wide")

st.title("🌱 SkyRice AI")
st.subheader("Smart Vertical Farming Capsule – Monitoring Prototype")
st.caption(
    "Educational demo using simulated readings and a synthetic ML dataset. "
    "It is not connected to real sensors and is not a validated crop-science tool."
)

if not MODEL_PATH.exists():
    st.warning("The ML model has not been trained yet. Run `python train_model.py` in the project terminal, then refresh this page.")
    st.code("python train_model.py\nstreamlit run app.py")
    st.stop()

model = joblib.load(MODEL_PATH)

with st.sidebar:
    st.header("About this prototype")
    st.write("The dashboard estimates a growing-condition category from four input values.")
    st.write("**Mist level** is a simulated 0–100 demo control value, not a measured particle concentration.")
    if METRICS_PATH.exists():
        import json
        metrics = json.loads(METRICS_PATH.read_text())
        st.metric("Synthetic test accuracy", f"{metrics['accuracy'] * 100:.1f}%")
        st.caption("This score applies only to the generated synthetic dataset.")

st.markdown("### 1. Choose how to enter capsule readings")
mode = st.radio(
    "Input method",
    ["Simulated sensor readings", "Manual input"],
    horizontal=True
)

if mode == "Simulated sensor readings":
    if "reading" not in st.session_state:
        st.session_state.reading = get_sensor_reading()
    if st.button("Generate new simulated reading"):
        st.session_state.reading = get_sensor_reading()
    reading = st.session_state.reading

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Temperature", f"{reading['temperature_c']} °C")
    c2.metric("Humidity", f"{reading['humidity_pct']} %")
    c3.metric("Light", f"{reading['light_lux']} lux")
    c4.metric("Mist level", f"{reading['mist_level']} / 100")
else:
    st.info("Enter sample values. These are illustrative ranges for the demo, not universal crop requirements.")
    c1, c2 = st.columns(2)
    with c1:
        temperature = st.slider("Temperature (°C)", 10.0, 38.0, 24.0, 0.5)
        humidity = st.slider("Relative humidity (%)", 25.0, 95.0, 65.0, 1.0)
    with c2:
        light = st.slider("Light intensity (lux)", 1000, 25000, 12000, 500)
        mist = st.slider("Simulated mist level (0–100)", 0.0, 100.0, 50.0, 1.0)
    reading = {
        "temperature_c": temperature,
        "humidity_pct": humidity,
        "light_lux": light,
        "mist_level": mist,
    }

st.markdown("### 2. Predict growing condition")
if st.button("Predict growing condition", type="primary"):
    input_frame = pd.DataFrame([reading])
    prediction = model.predict(input_frame)[0]
    probabilities = model.predict_proba(input_frame)[0]
    classes = model.classes_

    st.markdown("### Prediction")
    if prediction == "Favourable":
        st.success(f"Predicted condition: **{prediction}**")
    elif prediction == "Needs Attention":
        st.warning(f"Predicted condition: **{prediction}**")
    else:
        st.error(f"Predicted condition: **{prediction}**")

    probability_frame = pd.DataFrame({
        "Condition": classes,
        "Model probability": probabilities
    }).sort_values("Model probability", ascending=False)
    st.dataframe(
        probability_frame.style.format({"Model probability": "{:.1%}"}),
        use_container_width=True,
        hide_index=True
    )

    suggestions = []
    if not 18 <= reading["temperature_c"] <= 28:
        suggestions.append("Review the temperature setting against the needs of the selected crop.")
    if not 50 <= reading["humidity_pct"] <= 75:
        suggestions.append("Review humidity and ensure adequate ventilation.")
    if not 8000 <= reading["light_lux"] <= 18000:
        suggestions.append("Review light intensity and the crop's lighting requirements.")
    if not 30 <= reading["mist_level"] <= 70:
        suggestions.append("Review the simulated mist setting; do not change a real system without safe testing.")
    if not suggestions:
        suggestions.append("The inputs fall within this demo's illustrative target ranges.")

    st.markdown("### Suggestions")
    for item in suggestions:
        st.write(f"- {item}")

    st.caption(
        "The prediction reflects patterns in synthetic training labels. "
        "Do not use it to make real crop, irrigation, or nutrient decisions."
    )

st.divider()
st.markdown("### 3. Current capsule input")
st.dataframe(pd.DataFrame([reading]), use_container_width=True, hide_index=True)
st.caption("Future extension: connect real sensors and replace the synthetic dataset with crop-specific, expert-verified measurements.")
