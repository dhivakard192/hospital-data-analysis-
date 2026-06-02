# 🏥 Hospital Data Analysis - Exploratory Data Analysis (EDA)

## 📌 Project Overview
This project performs Exploratory Data Analysis (EDA) on a hospital dataset using Python. The goal is to understand patient demographics, medical conditions, treatment costs, hospital stays, outcomes, readmissions, and patient satisfaction.

## 🎯 Objectives
- Explore the structure of the dataset.
- Identify missing values and duplicate records.
- Analyze patient demographics.
- Study treatment costs and length of stay.
- Examine patient outcomes and readmission rates.
- Measure relationships between numerical variables.
- Generate visualizations to discover trends and patterns.
- Perform hypothesis testing using statistical methods.

## 🛠 Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- SciPy

## 📂 Dataset Features
The dataset contains the following key attributes:

- Age
- Gender
- Condition
- Procedure
- Cost
- Length_of_Stay
- Outcome
- Readmission
- Satisfaction

## 📊 Analysis Performed

### Data Exploration
- Dataset shape and dimensions
- Column names and data types
- First five records inspection

### Data Quality Checks
- Missing value detection
- Duplicate row identification

### Statistical Analysis
- Descriptive statistics
- Average patient age
- Average treatment cost
- Average length of stay
- Average satisfaction score

### Visualization
- Patient condition distribution
- Gender distribution
- Procedure frequency
- Treatment cost distribution
- Length of stay distribution
- Patient outcomes
- Readmission analysis
- Satisfaction score distribution
- Age vs Cost scatter plot
- Average cost by condition
- Correlation heatmap

### Hypothesis Testing
Pearson Correlation Test was used to determine whether a significant relationship exists between:

- Treatment Cost
- Length of Stay

Decision Rule:
- p-value < 0.05 → Significant relationship exists
- p-value ≥ 0.05 → No significant relationship found

## 📈 Key Insights
- Most common medical conditions identified.
- Gender distribution analyzed.
- Treatment cost trends examined.
- Length of stay patterns observed.
- Patient outcomes evaluated.
- Readmission trends studied.
- Satisfaction levels measured.
- Correlations between variables analyzed.

## ▶️ How to Run

### Install Required Libraries

```bash
pip install pandas numpy matplotlib scipy
```

### Run the Project

```bash
python hospital_analysis.py
```

## 📁 Project Structure

```
Hospital-Data-Analysis/
│
├── hospital data analysis.csv
├── hospital_analysis.py
├── README.md
└── screenshots/
```

## 🚀 Future Improvements
- Advanced statistical analysis
- Interactive dashboards using Power BI or Tableau
- Machine Learning models for prediction
- Automated reporting
