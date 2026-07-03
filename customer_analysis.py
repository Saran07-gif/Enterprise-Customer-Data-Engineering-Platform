import pandas as pd
import numpy as np

print("=" * 60)
print("ENTERPRISE CUSTOMER DATA ANALYSIS")
print("=" * 60)

# -----------------------------------
# Load Cleaned Dataset
# -----------------------------------
df = pd.read_csv("output/cleaned_customers.csv")

# -----------------------------------
# Basic Statistics
# -----------------------------------
total_customers = len(df)
total_revenue = df["purchase_amount"].sum()
average_purchase = np.mean(df["purchase_amount"])
maximum_purchase = np.max(df["purchase_amount"])
minimum_purchase = np.min(df["purchase_amount"])

print("\n===== CUSTOMER SUMMARY =====")
print("Total Customers :", total_customers)
print("Total Revenue   :", total_revenue)
print("Average Purchase:", round(average_purchase, 2))
print("Highest Purchase:", maximum_purchase)
print("Lowest Purchase :", minimum_purchase)

# -----------------------------------
# Gender Distribution
# -----------------------------------
print("\n===== GENDER DISTRIBUTION =====")
print(df["gender"].value_counts())

# -----------------------------------
# Membership Distribution
# -----------------------------------
print("\n===== MEMBERSHIP DISTRIBUTION =====")
print(df["membership"].value_counts())

# -----------------------------------
# City Wise Revenue
# -----------------------------------
print("\n===== CITY WISE REVENUE =====")

city_sales = (
    df.groupby("city")["purchase_amount"]
      .sum()
      .sort_values(ascending=False)
)

print(city_sales)

# -----------------------------------
# Top 5 Customers
# -----------------------------------
print("\n===== TOP 5 CUSTOMERS =====")

top_customers = (
    df.sort_values(
        by="purchase_amount",
        ascending=False
    )[["customer_name", "city", "purchase_amount"]]
)

print(top_customers.head())

# -----------------------------------
# Age Statistics
# -----------------------------------
print("\n===== AGE STATISTICS =====")

print("Average Age :", round(df["age"].mean(), 2))
print("Maximum Age :", df["age"].max())
print("Minimum Age :", df["age"].min())

print("\nAnalysis Completed Successfully.")