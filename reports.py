import pandas as pd

print("=" * 60)
print("CUSTOMER REPORT GENERATION")
print("=" * 60)

# -----------------------------------
# Load Cleaned Dataset
# -----------------------------------
df = pd.read_csv("output/cleaned_customers.csv")

# -----------------------------------
# Customer Summary Report
# -----------------------------------
report = (
    df.groupby("membership")
      .agg(
          Total_Customers=("customer_id", "count"),
          Total_Revenue=("purchase_amount", "sum"),
          Average_Purchase=("purchase_amount", "mean")
      )
      .reset_index()
)

# Round average purchase
report["Average_Purchase"] = report["Average_Purchase"].round(2)

print("\n===== CUSTOMER MEMBERSHIP REPORT =====")
print(report)

# -----------------------------------
# Save Report
# -----------------------------------
output_file = "output/customer_report.csv"

report.to_csv(output_file, index=False)

print("\nReport Generated Successfully!")
print("Saved to:", output_file)