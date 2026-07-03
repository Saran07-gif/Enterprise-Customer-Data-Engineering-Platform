import pandas as pd
from database import connect_database

df = pd.read_csv("dataset/customers.csv")

conn = connect_database()
cursor = conn.cursor()

print("Starting data import...")

for i, row in df.iterrows():
    cursor.execute("""
        INSERT INTO customers VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, (
        row["customer_id"],
        row["customer_name"],
        row["gender"],
        row["age"],
        row["city"],
        row["state"],
        row["country"],
        row["email"],
        row["phone"],
        row["purchase_amount"],
        row["purchase_date"],
        row["membership"]
    ))

conn.commit()

print("Data inserted successfully!")

cursor.close()
conn.close()