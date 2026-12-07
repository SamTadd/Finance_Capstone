"""
ISM2411 Capstone - Small Business Loan Portfolio Analysis
Author: Sam Tadd
Date: December 6, 2026

Business Questions:
1. Which industries have the highest loan default rates?
2. How do credit scores relate to loan default risk?
3. Which industries generate the most profit?
4. How are loans distributed across different loan statuses?
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("FINANCE CAPSTONE - DATA CLEANING")

# Load the original dataset
df = pd.read_csv("data/capstone_finance.csv")

print("\nOriginal Dataset Shape:")
print(df.shape)

# Standardize column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# Convert application dates and remove invalid dates
df["application_date"] = pd.to_datetime(
    df["application_date"], errors="coerce", format="mixed"
)
df = df.dropna(subset=["application_date"])

# Convert money columns into numeric values
for column in ["loan_amount", "profit"]:
    df[column] = (
        df[column].astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
    )
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Standardize industry names and correct spelling errors
df["industry"] = df["industry"].str.strip().str.title()

df["industry"] = df["industry"].replace({
    "Resturants": "Restaurants",
    "Constrction": "Construction"
})

# Handle missing regions and credit scores
df["region"] = df["region"].fillna("Unknown")
df["credit_score"] = df["credit_score"].fillna(
    df["credit_score"].median()
)

# Remove unusual employee values
df = df[df["employees"] != 9999]

# Remove duplicate rows
df = df.drop_duplicates()

# Display cleaned dataset information
print("\nCleaned Dataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nRemaining Duplicate Rows:")
print(df.duplicated().sum())

print("\nSummary Statistics:")
print(df.describe().to_string())

print("\nIndustry Categories:")
print(df["industry"].value_counts())

print("\nLoan Status Categories:")
print(df["loan_status"].value_counts())

# Save the cleaned dataset
df.to_csv("data/clean_data.csv", index=False)

print("\nCleaned dataset saved successfully!")


# FINANCIAL ANALYSIS

print("\nFINANCIAL ANALYSIS")

sns.set_theme(style="whitegrid")

# Question 1: Default rates by industry
df["defaulted"] = df["loan_status"] == "Default"

default_rates = (
    df.groupby("industry")["defaulted"].mean() * 100
).sort_values(ascending=False)

print("\nDefault Rates by Industry (%):")
print(default_rates.round(2))

plt.figure(figsize=(10, 6))
default_rates.plot(kind="bar", color="steelblue")
plt.title("Loan Default Rates by Industry")
plt.xlabel("Industry")
plt.ylabel("Default Rate (%)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/default_rates.png", dpi=300)
plt.close()
# Finding: Restaurants had the highest default rate at 19.88%.

# Question 2: Credit score and default risk
df["credit_group"] = pd.cut(
    df["credit_score"],
    bins=[0, 599, 669, 739, 850],
    labels=["Below 600", "600-669", "670-739", "740+"]
)

credit_defaults = (
    df.groupby("credit_group", observed=True)["defaulted"].mean() * 100
)

print("\nDefault Rates by Credit Score (%):")
print(credit_defaults.round(2))

plt.figure(figsize=(8, 5))
credit_defaults.plot(kind="bar", color="darkorange")
plt.title("Loan Default Rates by Credit Score")
plt.xlabel("Credit Score")
plt.ylabel("Default Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/credit_score_risk.png", dpi=300)
plt.close()
# Finding: Default rates ranged from 27.86% for scores below 600 to 3.39% for scores of 740 or higher.

# Question 3: Total profit by industry
industry_profit = (
    df.groupby("industry")["profit"].sum()
).sort_values(ascending=False)

print("\nTotal Profit by Industry ($):")
print(industry_profit.round(2))

plt.figure(figsize=(10, 6))
colors = [
    "seagreen" if value >= 0 else "indianred"
    for value in industry_profit
]
industry_profit.plot(kind="bar", color=colors)
plt.title("Total Loan Profit by Industry")
plt.xlabel("Industry")
plt.ylabel("Total Profit ($)")
plt.axhline(0, color="black", linewidth=0.8)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/industry_profit.png", dpi=300)
plt.close()
# Finding: Technology earned $1.92 million, while restaurants lost $4.56 million.

# Question 4: Distribution of loan statuses
status_counts = df["loan_status"].value_counts()

print("\nLoan Status Distribution:")
print(status_counts)

print("\nLoan Status Percentages:")
print((status_counts / len(df) * 100).round(2))

plt.figure(figsize=(8, 6))
status_counts.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90,
    colors=["steelblue", "seagreen", "indianred", "orange"]
)
plt.title("Distribution of Loan Statuses")
plt.ylabel("")
plt.tight_layout()
plt.savefig("charts/loan_status.png", dpi=300)
plt.close()
# Finding: Most loans were current, accounting for 67.31% of the portfolio.

# Overall portfolio performance
print("\nTotal Portfolio Profit ($):")
print(round(df["profit"].sum(), 2))

print("\nOverall Default Rate (%):")
print(round(df["defaulted"].mean() * 100, 2))

print("\nAll four charts saved successfully!")
