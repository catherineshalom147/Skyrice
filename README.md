# SkyRice AI – Smart Vertical Farming Prototype

A beginner-friendly Python + Machine Learning + Streamlit prototype for monitoring a vertical farming capsule and estimating whether its growing conditions are **Favourable**, **Needs Attention**, or **Poor**.

> **Important project scope:** This is a software prototype. It uses simulated sensor readings and a synthetic training dataset. It does not prove that airborne particles improve crop growth, and it is not connected to real hardware. In this prototype, `mist_level` is a simulated 0–100 control/monitoring value representing the intensity of a fine water/nutrient mist. It is not a measured particle concentration or a validated agronomic unit.

## What the project does

1. Creates a synthetic dataset of capsule environmental readings.
2. Trains a Random Forest classifier to classify growing conditions.
3. Displays live-like simulated sensor readings in a Streamlit dashboard.
4. Lets a user enter temperature, humidity, light, and mist level manually.
5. Shows a predicted growing-condition category and simple rule-based suggestions.

## Project structure

```text
SkyRice_AI/
├── app.py
├── train_model.py
├── sensor_simulator.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   └── synthetic_crop_data.csv     # created by train_model.py
└── models/
    ├── crop_condition_model.pkl    # created by train_model.py
    └── model_metrics.json          # created by train_model.py
```

## 1. Install Python

Use Python 3.10 or newer. Check:

```bash
python --version
```

## 2. Open the project in VS Code

Extract the ZIP file, open the `SkyRice_AI` folder in VS Code, then open the terminal.

## 3. Create and activate a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

If PowerShell blocks activation, use Command Prompt or run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## 4. Install libraries

```bash
pip install -r requirements.txt
```

## 5. Train the machine-learning model

```bash
python train_model.py
```

This creates the synthetic CSV dataset, trains a Random Forest model, prints evaluation metrics, and saves the model under `models/`.

## 6. Run the dashboard

```bash
streamlit run app.py
```

A browser tab should open. If it does not, copy the local URL shown in the terminal into your browser.

## 7. Try the dashboard

- Use **Simulated sensor readings** to generate a sample capsule reading.
- Or choose **Manual input** and move the sliders.
- Click **Predict growing condition**.
- Read the model prediction and the suggestions.

## How the ML part works

- **Inputs:** temperature (°C), relative humidity (%), light intensity (lux), and simulated mist level (0–100).
- **Target:** `Favourable`, `Needs Attention`, or `Poor`.
- **Algorithm:** Random Forest Classifier.
- **Dataset:** generated locally by `train_model.py` using transparent synthetic rules.

The model is a learning demonstration, not a validated crop-science model. The synthetic labels are generated from illustrative thresholds. For a real agricultural system, replace the synthetic data with measurements and expert-labelled data for a specific crop and growth stage, then validate the model in real conditions.

## Current limitations and future improvements

- Connect actual sensors such as DHT22 (temperature/humidity), BH1750 (light), and a suitable mist-flow or humidity sensor.
- Store timestamped sensor readings in SQLite or MySQL.
- Collect real crop-specific data and retrain the model.
- Add capsule-wise monitoring and alerts.
- Test mist delivery safely with a controlled prototype and expert guidance.

## GitHub upload

1. Create a new GitHub repository named `SkyRice-AI`.
2. In VS Code, open the extracted project folder.
3. Run:

```bash
git init
git add .
git commit -m "Initial SkyRice AI prototype"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/SkyRice-AI.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. If the folder is already connected to a remote repository, do not run `git remote add origin` again; check it with `git remote -v`.

## Resume description (use only after you have run and understood it)

**SkyRice AI – Smart Vertical Farming Monitoring Prototype**
- Built a Python and Streamlit prototype to monitor simulated environmental conditions in vertical farming capsules.
- Trained a Random Forest classifier on a synthetic dataset to classify growing conditions.
- Added interactive sensor simulation, manual input, predictions, and basic condition-based suggestions.

Be transparent that the current version uses simulated sensor data and a synthetic dataset.
