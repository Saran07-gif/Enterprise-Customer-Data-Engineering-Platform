import pandas as pd
import numpy as np

print("=" * 60)
print("CUSTOMER DATA CLEANING")
print("=" * 60)

# Load dataset
df = pd.read_csv("dataset/customers.csv")

print("\nOriginal Dataset")
print(df.head())

print("\nTotal Records :", len(df))

# -----------------------------
# Remove Duplicate Records
# -----------------------------
df = df.drop_duplicates()

# -----------------------------
# Fill Missing Values
# -----------------------------
df["customer_name"] = df["customer_name"].fillna("Unknown")
df["gender"] = df["gender"].fillna("Unknown")
df["age"] = df["age"].fillna(df["age"].mean())
df["city"] = df["city"].fillna("Unknown")
df["state"] = df["state"].fillna("Unknown")
df["country"] = df["country"].fillna("India")
df["email"] = df["email"].fillna("Not Available")
df["phone"] = df["phone"].fillna("Not Available")
df["purchase_amount"] = df["purchase_amount"].fillna(0)
df["membership"] = df["membership"].fillna("Bronze")

# Convert age to integer
df["age"] = df["age"].astype(int)

print("\nCleaned Dataset")
print(df.head())

print("\nTotal Records After Cleaning :", len(df))

# -----------------------------
# Save Cleaned Dataset
# -----------------------------
output_file = "output/cleaned_customers.csv"

df.to_csv(output_file, index=False)

print("\nCleaned dataset saved successfully.")
print("Location :", output_file)