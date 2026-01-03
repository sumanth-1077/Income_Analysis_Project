# Income Analysis — Adult Census Dataset

This project analyzes demographic and employment data to understand factors that influence earning potential. The dataset is based on the Adult Census (UCI) dataset and contains attributes such as age, education, weekly working hours, and income classification.

The goal is to clean the data, remove outliers, and study how different factors relate to earning potential (whether income is **> 50K per year**).

---

## 🎯 Project Objectives

The analysis performs the following tasks:

1. **Remove data with missing values**
2. **Remove outliers** using the IQR method
3. **Establish the importance of weekly working hours on earning potential**
4. **Find features highly correlated with earning potential**
5. **Analyze the relationship between education years and earning potential**
6. **Analyze the relationship between age and earning potential**

---

## 📂 Project Structure

| File | Description |
|------|------------|
| `adult.data` | Dataset containing demographic records |
| `adult.names` | Dataset description and attribute metadata |
| `main.py` | Python script that performs the analysis |
| `requirements.txt` | Required Python dependencies |
| `README.md` | Project documentation (this file) |

---

## 🧹 Data Preprocessing Steps

The script performs the following preprocessing:

- Loads the dataset and applies column names
- Replaces `?` values and **removes missing records**
- Removes **outliers (IQR method)** from numeric fields:
  - `age`, `fnlwgt`, `education_num`
  - `capital_gain`, `capital_loss`
  - `hours_per_week`
- Converts income into a binary numeric field:
  - `<=50K` → 0  
  - `>50K` → 1  

---

## 📊 Analysis Performed

### ✔ Weekly Working Hours vs Earning Potential
- Computes correlation between **hours_per_week** and income
- Buckets working hours and calculates probability of earning **>50K**

### ✔ Feature Correlation with Earning Potential
- Computes correlation between numeric features and income
- Identifies strongest predictors

### ✔ Education Years vs Earning Potential
- Uses `education_num` (years of schooling)
- Calculates likelihood of income **>50K** by education level

### ✔ Age vs Earning Potential
- Computes income probability across different age groups

Plots are generated for each relationship.

---

## 💾 Output Files (Generated Automatically)

After running the script, these files are created:

| File | Description |
|------|------------|
| `output_hours_vs_income.csv` | Weekly hours vs income probability |
| `output_education_vs_income.csv` | Education years vs income probability |
| `output_age_vs_income.csv` | Age vs income probability |
| `output_feature_correlations.csv` | Feature correlation values |

---

## ▶️ How to Run the Project

### 1️⃣ Install Dependencies

### 2️⃣ Run the Script

### 3️⃣ View Results
- Plots open automatically
- CSV outputs are saved in the project folder

---

## 🧠 Key Insights (Summary)

- Higher **education years** significantly increase earning potential  
- **Age and experience** correlate positively with income  
- Working **40+ hours per week** increases earning probability  
- Education is a **stronger predictor** than working hours alone  

---

## 🚀 Possible Future Enhancements

- Add machine learning model (logistic regression / random forest)
- Include categorical feature analysis (occupation, workclass, gender)
- Build dashboard or interactive visualization
- Convert analysis into Jupyter Notebook

---


