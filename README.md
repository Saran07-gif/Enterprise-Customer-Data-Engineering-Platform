# Enterprise Customer Data Engineering Platform

## Project Overview

The Enterprise Customer Data Engineering Platform is developed using Python, NumPy, Pandas, and MySQL. It is designed to manage customer data efficiently by importing, cleaning, analyzing, and generating reports from customer datasets.

The platform demonstrates the complete customer data engineering process, from data ingestion to analytics and reporting.

---

## Objectives

- Import customer data from CSV files.
- Store customer information in a MySQL database.
- Clean and validate customer records.
- Perform customer analytics.
- Generate customer reports automatically.
- Demonstrate data engineering concepts using Python.

---

## Technologies Used

- Python
- NumPy
- Pandas
- MySQL

---

## Project Structure

```
Enterprise Customer Data Engineering Platform
│
├── dataset
│   └── customers.csv
│
├── output
│   ├── cleaned_customers.csv
│   └── customer_report.csv
│
├── customer_analysis.py
├── data_cleaning.py
├── database.py
├── import_data.py
├── main.py
├── reports.py
├── README.md
├── requirements.txt
└── schema.sql
```

---

## Features

- Import customer dataset
- Store customer records in MySQL
- Remove duplicate records
- Handle missing values
- Customer purchase analysis
- Membership analysis
- City-wise revenue analysis
- Customer report generation
- CSV report export

---

## Dataset

The project uses a CSV dataset containing:

- Customer ID
- Customer Name
- Gender
- Age
- City
- State
- Country
- Email
- Phone
- Purchase Amount
- Purchase Date
- Membership

---

## Modules

### database.py

Connects Python to the MySQL database.

### import_data.py

Imports customer data from the CSV file into MySQL.

### data_cleaning.py

Removes duplicate records and fills missing values.

### customer_analysis.py

Performs statistical analysis on customer data using Pandas and NumPy.

### reports.py

Generates membership-wise summary reports and exports them as CSV.

### main.py

Provides a menu-driven interface to execute all project modules.

---

## Output Files

- cleaned_customers.csv
- customer_report.csv

---

## How to Run

Install the required packages:

```bash
py -m pip install -r requirements.txt
```

Run the main program:

```bash
py main.py
```

Choose the desired option from the menu to import data, clean data, analyze customer information, or generate reports.

---

## Future Enhancements

- Customer segmentation
- Machine learning-based customer prediction
- Interactive dashboard
- Data visualization
- Automated email reports

---

## Conclusion

This project demonstrates a complete customer data engineering workflow using Python, NumPy, Pandas, and MySQL. It provides an efficient solution for managing customer information, performing analytics, and generating reports for business decision-making.