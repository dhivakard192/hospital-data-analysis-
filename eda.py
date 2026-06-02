# ==================================================
# HOSPITAL DATA ANALYSIS - EXPLORATORY DATA ANALYSIS
# ==================================================

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------
# LOAD DATASET
# --------------------------------------------------
df = pd.read_csv("hospital data analysis.csv")

print("="*50)
print("HOSPITAL DATA ANALYSIS")
print("="*50)

# --------------------------------------------------
# BASIC INFORMATION
# --------------------------------------------------
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nFirst 5 Rows:")
print(df.head())

# --------------------------------------------------
# MISSING VALUES
# --------------------------------------------------
print("\nMissing Values:")
print(df.isnull().sum())

# --------------------------------------------------
# DUPLICATE VALUES
# --------------------------------------------------
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# --------------------------------------------------
# DESCRIPTIVE STATISTICS
# --------------------------------------------------
print("\nStatistical Summary:")
print(df.describe())

# --------------------------------------------------
# AVERAGE AGE
# --------------------------------------------------
print("\nAverage Age:")
print(df['Age'].mean())

# --------------------------------------------------
# CONDITION ANALYSIS
# --------------------------------------------------
print("\nCondition Counts:")
print(df['Condition'].value_counts())

plt.figure(figsize=(8,5))
df['Condition'].value_counts().plot(kind='bar')
plt.title("Patient Conditions")
plt.xlabel("Condition")
plt.ylabel("Number of Patients")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# --------------------------------------------------
# GENDER DISTRIBUTION
# --------------------------------------------------
print("\nGender Distribution:")
print(df['Gender'].value_counts())

plt.figure(figsize=(6,4))
df['Gender'].value_counts().plot(kind='bar')
plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.show()

# --------------------------------------------------
# PROCEDURE ANALYSIS
# --------------------------------------------------
print("\nProcedure Counts:")
print(df['Procedure'].value_counts())

plt.figure(figsize=(8,5))
df['Procedure'].value_counts().plot(kind='bar')
plt.title("Medical Procedures")
plt.xlabel("Procedure")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# --------------------------------------------------
# COST ANALYSIS
# --------------------------------------------------
print("\nAverage Treatment Cost:")
print(df['Cost'].mean())

print("\nMaximum Treatment Cost:")
print(df['Cost'].max())

print("\nMinimum Treatment Cost:")
print(df['Cost'].min())

plt.figure(figsize=(7,5))
plt.hist(df['Cost'], bins=20)
plt.title("Treatment Cost Distribution")
plt.xlabel("Cost")
plt.ylabel("Frequency")
plt.show()

# --------------------------------------------------
# LENGTH OF STAY ANALYSIS
# --------------------------------------------------
print("\nAverage Length of Stay:")
print(df['Length_of_Stay'].mean())

plt.figure(figsize=(7,5))
plt.hist(df['Length_of_Stay'], bins=15)
plt.title("Length of Stay Distribution")
plt.xlabel("Days")
plt.ylabel("Frequency")
plt.show()

# --------------------------------------------------
# OUTCOME ANALYSIS
# --------------------------------------------------
print("\nPatient Outcomes:")
print(df['Outcome'].value_counts())

plt.figure(figsize=(7,5))
df['Outcome'].value_counts().plot(kind='bar')
plt.title("Patient Outcomes")
plt.xlabel("Outcome")
plt.ylabel("Count")
plt.show()

# --------------------------------------------------
# READMISSION ANALYSIS
# --------------------------------------------------
print("\nReadmission Analysis:")
print(df['Readmission'].value_counts())

plt.figure(figsize=(6,4))
df['Readmission'].value_counts().plot(kind='bar')
plt.title("Readmission Status")
plt.xlabel("Readmission")
plt.ylabel("Count")
plt.show()

# --------------------------------------------------
# SATISFACTION ANALYSIS
# --------------------------------------------------
print("\nAverage Satisfaction Score:")
print(df['Satisfaction'].mean())

plt.figure(figsize=(7,5))
plt.hist(df['Satisfaction'], bins=10)
plt.title("Patient Satisfaction")
plt.xlabel("Rating")
plt.ylabel("Frequency")
plt.show()

# --------------------------------------------------
# AGE VS COST
# --------------------------------------------------
plt.figure(figsize=(7,5))
plt.scatter(df['Age'], df['Cost'])
plt.title("Age vs Treatment Cost")
plt.xlabel("Age")
plt.ylabel("Cost")
plt.show()

# --------------------------------------------------
# COST BY CONDITION
# --------------------------------------------------
cost_by_condition = df.groupby('Condition')['Cost'].mean()

print("\nAverage Cost by Condition:")
print(cost_by_condition)

plt.figure(figsize=(8,5))
cost_by_condition.plot(kind='bar')
plt.title("Average Cost by Condition")
plt.xlabel("Condition")
plt.ylabel("Average Cost")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# --------------------------------------------------
# CORRELATION ANALYSIS
# --------------------------------------------------
numerical_cols = ['Age', 'Cost', 'Length_of_Stay', 'Satisfaction']

corr = df[numerical_cols].corr()

print("\nCorrelation Matrix:")
print(corr)

plt.figure(figsize=(6,5))
plt.imshow(corr)
plt.colorbar()

plt.xticks(range(len(corr.columns)), corr.columns, rotation=45)
plt.yticks(range(len(corr.columns)), corr.columns)

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# --------------------------------------------------
# HYPOTHESIS TESTING
# --------------------------------------------------
from scipy.stats import pearsonr

corr_value, p_value = pearsonr(df['Cost'], df['Length_of_Stay'])

print("\nHypothesis Test")
print("----------------")
print("Correlation between Cost and Length of Stay")
print("Correlation:", corr_value)
print("P-value:", p_value)

if p_value < 0.05:
    print("Significant relationship exists.")
else:
    print("No significant relationship found.")

# --------------------------------------------------
# FINAL INSIGHTS
# --------------------------------------------------
print("\nEDA COMPLETED SUCCESSFULLY")
print("\nInsights:")
print("1. Most common medical conditions identified.")
print("2. Cost distribution analyzed.")
print("3. Patient outcomes evaluated.")
print("4. Readmission trends studied.")
print("5. Satisfaction scores analyzed.")
print("6. Correlation between numerical variables measured.")
print("7. Potential trends and patterns discovered.")
