# 🏡 AI House Price Prediction System

An end-to-end machine learning project for predicting residential property prices using advanced regression models and an interactive Streamlit dashboard.

This project was developed as a practical demonstration of how different real-estate features influence house pricing using real-world housing market data.

---

# 📌 Project Overview

This system is not just a basic machine learning notebook.

The project includes:

- Exploratory Data Analysis (EDA)
- Data preprocessing pipeline
- Multiple regression model benchmarking
- Ensemble learning experiments
- Model persistence
- Interactive prediction dashboard
- Real-time single property valuation

The main objective of this project is to analyze how different property characteristics affect house prices and provide an interactive AI-powered valuation system.

---

# 🧠 Machine Learning Pipeline

The project uses a complete ML workflow:

## Data Analysis
- Missing value analysis
- Feature correlation analysis
- Distribution visualization
- Outlier inspection

## Data Preprocessing
- Median imputation for numeric features
- Mode imputation for categorical features
- OneHotEncoding
- Feature scaling
- Pipeline-based preprocessing

## Model Training
Several regression algorithms were trained and compared:

- Random Forest Regressor
- XGBoost Regressor
- LightGBM Regressor
- CatBoost Regressor

The best-performing model was selected and exported for production inference.

---

# 📊 Model Performance

| Model | R² Score |
|---|---|
| XGBoost | ~0.91 |
| CatBoost | ~0.89 |
| RandomForest | ~0.89 |
| LightGBM | ~0.88 |

The final model achieved approximately **91% variance explanation** on unseen validation data.

---

# 🎛️ Dashboard Features

The Streamlit dashboard provides:

- Real-time house price prediction
- Interactive UI controls
- User-friendly property configuration
- AI-based valuation insights
- Single-property inference workflow
- Clean enterprise-style interface

Users can adjust features such as:

- Property quality
- Living area
- Garage capacity
- Basement size
- Lot area
- House style
- Number of rooms
- Construction year

and instantly receive an estimated property valuation.

---

# ⚠️ Important Note

This project uses the well-known Kaggle House Prices dataset primarily for educational and portfolio purposes.

The purpose of the system is:

- Demonstrating feature impact on housing prices
- Building an end-to-end ML workflow
- Practicing production-oriented model deployment
- Designing interactive AI dashboards

This is not intended to be a real-world commercial appraisal engine.

---

# 🏗️ Tech Stack

## Machine Learning
- Scikit-learn
- XGBoost
- LightGBM
- CatBoost

## Data Processing
- Pandas
- NumPy

## Visualization
- Matplotlib
- Seaborn

## Dashboard
- Streamlit

---

# 📁 Project Structure

```bash
House-Price-Prediction/
│
├── app/
│   └── app.py
│
├── data/
│   ├── train.csv
│   └── test.csv
│
├── models/
│   └── house_price_model.pkl
│
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_preprocessing.ipynb
│   └── 03_training.ipynb
│
├── outputs/
│   └── submission.csv
│
├── requirements.txt
│
└── README.md
```

---

# 🚀 Running the Project

## Install dependencies

```bash
pip install -r requirements.txt
```

## Run dashboard

```bash
cd app
streamlit run app.py
```

---

# 📷 Dashboard Preview

Add your dashboard screenshots here.

Example:

```bash
screenshots/dashboard.png
```

---

# 🔮 Future Improvements

Possible future upgrades:

- SHAP Explainability
- Multi-model ensemble inference
- Price confidence intervals
- Geographic map integration
- Real-estate analytics dashboard
- Cloud deployment
- Historical prediction tracking

---

# 📚 Dataset

Dataset used:

House Prices - Advanced Regression Techniques

Source:
Kaggle Housing Dataset

---

# 👨‍💻 Author

Developed as an AI/ML portfolio project focused on:

- regression modeling
- real-estate analytics
- production ML workflows
- interactive AI systems
- dashboard engineering