# 📊 Automated EDA Machine
### Web-Based Automated Exploratory Data Analysis Platform

Automated EDA Machine is a **local, web-based exploratory data analysis (EDA) system** built using **Flask, Python, and modern frontend technologies**.  
It allows users to upload datasets and instantly receive **statistical summaries, data quality insights, and rich visualizations** through an interactive dashboard — **no coding required**.

This project acts as a **decision-support analytics tool** for students, analysts, and data scientists to quickly understand datasets before modeling.

---

## 🎯 Project Objective

The objective of this project is to:

- Automate the exploratory data analysis process
- Provide instant dataset profiling
- Detect column data types automatically
- Identify missing values and data quality issues
- Generate meaningful statistical summaries
- Visualize data distributions and relationships
- Reduce repetitive manual EDA effort

This system **does not perform predictions or ML training**.  
It focuses purely on **data understanding and visualization**.

---

## 🧠 System Architecture

The system follows a **modular backend–frontend architecture**, ensuring clarity, scalability, and maintainability.

### Core Components

#### 1. Data Ingestion Module
- Accepts **CSV, XLSX, XLS** files
- Validates uploaded datasets
- Loads data using Pandas

#### 2. EDA Engine
- Computes dataset shape (rows × columns)
- Detects numerical, categorical, datetime, and boolean features
- Calculates missing value counts and percentages
- Generates descriptive statistics

#### 3. Visualization Engine
- Automatically generates:
  - Histograms
  - Boxplots
  - Count plots (top categories)
  - Correlation heatmaps
- Uses **Matplotlib & Seaborn** in headless mode (Flask-safe)

#### 4. Interactive Dashboard
- Graph-type selection via checkboxes
- **Select All / Clear All** controls
- Empty-state handling when no graphs are selected
- Responsive dark SaaS-style UI

---

## 🎯 Tech Stack

<p align="center">
<img src="https://img.shields.io/badge/Python-Core%20Language-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/Flask-Web%20Framework-black?style=for-the-badge&logo=flask"/>
</p>

<p align="center">
<img src="https://img.shields.io/badge/Pandas-Data%20Processing-150458?style=for-the-badge&logo=pandas"/>
<img src="https://img.shields.io/badge/NumPy-Computation-013243?style=for-the-badge&logo=numpy&logoColor=white"/>
<img src="https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Seaborn-Statistical%20Plots-4C72B0?style=for-the-badge"/>
</p>

<p align="center">
<img src="https://img.shields.io/badge/HTML5-Frontend-E34F26?style=for-the-badge&logo=html5&logoColor=white"/>
<img src="https://img.shields.io/badge/CSS3-Premium%20UI-1572B6?style=for-the-badge&logo=css3&logoColor=white"/>
<img src="https://img.shields.io/badge/JavaScript-Interactivity-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black"/>
</p>

---

## 📸 Application Screenshots

> *(Add screenshots from your project here)*

- Landing Page – Dataset Upload  
- Dashboard KPI Overview  
- Feature Overview Table  
- Graph Controls Panel  
- Automated Visual Insights  

Example:
```md
![Landing Page](screenshots/landing.png)
![Dashboard](screenshots/dashboard.png)


```
```
automated-eda-machine/
│
├── app.py                  # Flask application
├── eda_engine.py           # Core EDA logic
├── requirements.txt
├── README.md
│
├── templates/
│   ├── index.html          # Landing page
│   └── dashboard.html      # EDA dashboard
│
├── static/
│   ├── css/
│   │   └── style.css       # UI styling
│   ├── js/
│   │   ├── main.js         # Graph controls
│   │   └── upload.js       # Upload UI feedback
│   └── plots/              # Generated plots
│
└── uploads/                # Uploaded datasets

```

## ▶️ How to Run

```bash
pip install -r requirements.txt
python app.py
```

Open browser at:
```
http://127.0.0.1:5000/
```


## 👨‍💻 Creator

**Krunal Jadhav**  
AI & Data Science Engineer

---
## ⚠️ Disclaimer

This tool is intended for **exploratory and educational purposes only**.  
Final analytical and business decisions should be made by domain experts.

---

