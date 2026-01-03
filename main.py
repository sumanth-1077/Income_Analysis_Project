import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# ------------------------------------
# Create output folders
# ------------------------------------
os.makedirs("outputs", exist_ok=True)

# ------------------------------------
# Load Dataset
# (file is in same folder as main.py)
# ------------------------------------
cols = [
    "age","workclass","fnlwgt","education","education_num","marital_status",
    "occupation","relationship","race","sex","capital_gain","capital_loss",
    "hours_per_week","native_country","income"
]

df = pd.read_csv(
    "adult.data",
    header=None,
    names=cols,
    na_values=["?"," ?"]
)

print("Original rows:", len(df))

# ------------------------------------
# 1) Remove Missing Values
# ------------------------------------
df_clean = df.dropna().copy()
print("After removing missing values:", len(df_clean))

# ------------------------------------
# 2) Remove Outliers (IQR Method)
# ------------------------------------
numeric_cols = ["age","fnlwgt","education_num",
                "capital_gain","capital_loss","hours_per_week"]

Q1 = df_clean[numeric_cols].quantile(0.25)
Q3 = df_clean[numeric_cols].quantile(0.75)
IQR = Q3 - Q1

df_no_outliers = df_clean[
    ~(((df_clean[numeric_cols] < (Q1 - 1.5 * IQR)) |
       (df_clean[numeric_cols] > (Q3 + 1.5 * IQR))).any(axis=1))
].copy()

print("After removing outliers:", len(df_no_outliers))

# Encode income as binary
df_no_outliers["income_bin"] = (df_no_outliers["income"].str.contains(">")).astype(int)

# ------------------------------------
# 3) Weekly Working Hours vs Income
# ------------------------------------
hours_corr = df_no_outliers[["hours_per_week","income_bin"]].corr().iloc[0,1]
print("\nCorrelation (hours_per_week vs earning potential):", round(hours_corr,4))

df_no_outliers["hours_bucket"] = (df_no_outliers["hours_per_week"]//5)*5
hours_income = (
    df_no_outliers.groupby("hours_bucket")["income_bin"]
    .mean()
    .reset_index()
)

plt.figure()
plt.plot(hours_income["hours_bucket"], hours_income["income_bin"])
plt.xlabel("Hours per Week (bucketed)")
plt.ylabel("Probability of >50K Income")
plt.title("Weekly Working Hours vs Earning Probability")
plt.tight_layout()
plt.savefig("outputs/weekly_hours_vs_income.png")
plt.close()

# ------------------------------------
# 4) Feature Correlation with Income
# ------------------------------------
corr_features = (
    df_no_outliers[numeric_cols + ["income_bin"]]
    .corr()["income_bin"]
    .sort_values(ascending=False)
)

print("\nCorrelation of features with earning potential:")
print(corr_features)

# ------------------------------------
# 5) Education vs Earning Potential
# ------------------------------------
edu_income = (
    df_no_outliers.groupby("education_num")["income_bin"]
    .mean()
    .reset_index()
)

plt.figure()
plt.plot(edu_income["education_num"], edu_income["income_bin"])
plt.xlabel("Education_num (Years of Education)")
plt.ylabel("Probability of >50K Income")
plt.title("Education vs Earning Potential")
plt.tight_layout()
plt.savefig("outputs/education_vs_income.png")
plt.close()

# ------------------------------------
# 6) Age vs Earning Potential
# ------------------------------------
age_income = (
    df_no_outliers.groupby("age")["income_bin"]
    .mean()
    .reset_index()
)

plt.figure()
plt.plot(age_income["age"], age_income["income_bin"])
plt.xlabel("Age")
plt.ylabel("Probability of >50K Income")
plt.title("Age vs Earning Potential")
plt.tight_layout()
plt.savefig("outputs/age_vs_income.png")
plt.close()



print("\nSaved files in /outputs folder:")
print("- weekly_hours_vs_income.png")
print("- education_vs_income.png")
print("- age_vs_income.png")

