# 📊 End-to-End Sales Forecasting & Demand Intelligence System

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Live-FF4B4B.svg?style=for-the-badge&logo=streamlit)
![XGBoost](https://img.shields.io/badge/XGBoost-Regressive%20Engine-green.svg?style=for-the-badge&logo=xgboost)
![Data-Science](https://img.shields.io/badge/Data--Science-Analytics-orange.svg?style=for-the-badge&logo=jupyter)

An enterprise-grade forecasting architecture designed to resolve inventory overstocking and unexpected customer stockouts. This system ingests multi-year continuous daily transactional data, processes core statistical breakdowns, flags structural outliers, clusters sub-categories by demand volatility, and deploys an interactive decision-support interface for operations management.

---

## 🎯 Core Project Objectives
* **Statistical Insights:** Extracted macro performance matrices across regional and categorical business layers.
* **Predictive Performance:** Evaluated multiple architectures (SARIMA, Facebook Prophet, XGBoost) using continuous lookback matrices to isolate minimum-error systems.
* **Anomaly Diagnostics:** Configured parallel statistical outlier tracking using global distribution Z-Scores and Isolation Forest limits.
* **Demand Segmentation:** Applied unsupervised K-Means clustering integrated with Principal Component Analysis (PCA) to map structural product archetypes.
* **Production Deployment:** Delivered a working multi-page interactive application hosted live on Streamlit Cloud.

---

## 📦 Repository Architecture
* **app.py** - Core Streamlit multi-page web application  
* **requirements.txt** - Operational library dependency matrix  
* **train.csv** - Historical continuous daily sales dataset  
* **vgsales.csv** - Supplementary cross-source tracking verification dataset  

---

## 📈 Model Performance Benchmark Matrix

Our predictive core was backtested against the final 6-month historical window using standardized metrics:

| Model Structure | Mean Absolute Error (MAE) | Root Mean Squared Error (RMSE) | MAPE (%) | Validation Status |
| :--- | :---: | :---: | :---: | :---: |
| SARIMA | 13,636.48 | 15,751.40 | 16.77% | Baseline |
| Facebook Prophet | 9,867.63 | 11,455.09 | 12.44% | Intermediate |
| XGBoost (Lag Core Engine) | 2,070.91 | 2,861.32 | 2.29% | PRODUCTION RECOMMENDED |

---

## 🚨 System Diagnostic Findings
* **Macro Catalyst Spikes:** Continuous demand jumps were isolated uniformly around March (Q1 promotion targets) and November (Festive clearance cycles).
* **Inventory Tiers:** Sub-categories like Copiers & Machines were mapped to high-volatility, high-scale tiers, necessitating adaptive safety buffers rather than fixed long-term storage configurations.

---

## 🛠️ Technology Stack & Dependencies
* **Core Language:** Python 3.x
* **Time-Series Analysis & Engines:** Statsmodels, Facebook Prophet, XGBoost Regressor
* **Statistical Clustering & Vectors:** Scikit-Learn (K-Means, PCA, Isolation Forest)
* **Visualization Interface:** Matplotlib, Seaborn, Streamlit Web Server Layouts

---

## 🚀 Local Installation & Execution

To replicate the predictive workspace locally, execute the following parameters within your environment:

1. Clone this enterprise repository layout:
   git clone https://github.com/prashant-rai99/sales-forecasting.git
   cd sales-forecasting

2. Standardize operational dependency configurations:
   pip install -r requirements.txt

3. Launch the reactive dashboard microserver locally:
   streamlit run app.py

---
**Developed by Prashant Rai** - *Computer Science & Engineering (Artificial Intelligence Specialist)*
