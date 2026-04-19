# 🛒 Retail Sales Forecasting & Inventory Optimization System

## 📌 Overview

This project is an end-to-end data analytics solution designed to forecast retail sales and optimize inventory decisions. It simulates a real-world retail environment using historical sales data and provides actionable insights for demand planning and stock management.

The system combines **time-series forecasting** with **inventory optimization techniques** to help businesses reduce stockouts, avoid overstocking, and improve operational efficiency.

---

## 🎯 Key Objectives

* 📈 Forecast future sales using historical data
* 📊 Analyze sales trends and patterns
* 📦 Optimize inventory using safety stock and reorder point
* 📉 Reduce stockouts and excess inventory
* 💼 Build a portfolio-ready industry-style project

---

## 🧠 Problem Statement

Retail businesses often face:

* ❌ Stockouts → Lost sales
* ❌ Overstocking → Increased holding cost
* ❌ Poor demand planning

This project solves these challenges using a **data-driven approach**.

---

## ⚙️ Workflow

1. **Data Collection**

   * Walmart retail sales dataset

2. **Data Preprocessing**

   * Date conversion (handled DD-MM-YYYY format)
   * Missing value handling
   * Data cleaning

3. **Exploratory Data Analysis (EDA)**

   * Sales trends over time
   * Monthly analysis
   * Store-wise performance
   * Correlation analysis

4. **Feature Engineering**

   * Time-based features (year, month, day, weekday)
   * Lag-based insights

5. **Sales Forecasting**

   * Implemented **Rolling Average (Moving Average) Model**
   * Chosen for:

     * Simplicity
     * Stability
     * Interpretability

6. **Inventory Optimization**

   * **Safety Stock Formula:**
     [
     Safety\ Stock = Z \times \sigma \times \sqrt{Lead\ Time}
     ]
   * **Reorder Point Formula:**
     [
     ROP = (Average\ Demand \times Lead\ Time) + Safety\ Stock
     ]

7. **Visualization & Dashboard**

   * Forecast vs Actual graph
   * Inventory insights
   * Streamlit dashboard

---

## 🧰 Tech Stack

* **Language:** Python
* **Libraries:** Pandas, NumPy, Matplotlib, Seaborn
* **Model:** Rolling Average (Time-Series Baseline)
* **Visualization:** Matplotlib, Streamlit
* **Tools:** VS Code, Jupyter Notebook

---

## 📁 Project Structure

```id="yb2z9j"
Retail_Sales_Forecasting/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_loading.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_feature_engineering.ipynb
│   └── 04_model_building.ipynb
│
├── src/
│   ├── data_preprocessing.py
│   ├── feature_engineering.py
│   ├── forecasting.py
│   └── inventory.py
│
├── outputs/
│   ├── forecasts.csv
│   ├── inventory_report.csv
│   └── plots/
│
├── images/
│   ├── eda_plots/
│   └── dashboard_screenshots/
│
├── app/
│   └── app.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 📊 Results

* ✔ Successfully generated sales forecasts
* ✔ Identified trends and patterns
* ✔ Calculated optimal inventory levels
* ✔ Created visual insights and dashboard

---

## 📸 Sample Outputs

### 📈 Forecast vs Actual

(Add image here)

```id="n7b9u1"
images/eda_plots/simple_forecast.png
```

### 📦 Dashboard

(Add image here)

```id="lvqgpt"
images/dashboard_screenshots/dashboard.png
```

---

## 🚀 How to Run the Project

### 1️⃣ Clone the repository

```bash id="sr6jyd"
git clone <your-repo-link>
cd Retail_Sales_Forecasting
```

### 2️⃣ Create virtual environment

```bash id="p7i3p6"
python -m venv .venv
.\.venv\Scripts\activate
```

### 3️⃣ Install dependencies

```bash id="gk1cqs"
pip install -r requirements.txt
```

### 4️⃣ Run pipeline

```bash id="5sxh86"
python main.py
```

### 5️⃣ Run dashboard

```bash id="6t3q4n"
streamlit run app/app.py
```

---

## 🔮 Future Improvements

* Advanced models (Prophet, ARIMA, XGBoost)
* Multi-store forecasting
* Real-time data integration
* Cloud deployment

---

## 💬 Conclusion

This project demonstrates how data analytics and forecasting can be applied to solve real-world retail problems. By combining forecasting with inventory optimization, it provides a practical solution for improving efficiency and decision-making.

---

## 🧠 Key Learnings

* Time-series forecasting basics
* Data preprocessing & feature engineering
* Inventory optimization techniques
* End-to-end project development

---

## 🤝 Connect

If you found this project interesting, feel free to connect or reach out!

MALAVIKA P
linkedin.com/in/malavika-p-5977b0316

---
