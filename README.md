# Online Retail Excel Automation & Data Cleaning Pipeline

An automated, modular Python pipeline designed to clean, validate, and process raw e-commerce transaction data from Excel files using pandas.

## Project Overview

Raw retail datasets often contain duplicate entries, missing product descriptions, cancelled invoices, and invalid pricing. This project automates the end-to-end preprocessing workflow—transforming raw Excel records into an analysis-ready dataset with calculated transaction revenues.

## Key Cleaning & Processing Steps

The pipeline (src/cleaner.py) executes the following sequential transformations on the **Online Retail** dataset:

1. **Duplicate Removal:** Eliminates exact duplicate transaction records (541,909 $\rightarrow$ 536,641 rows).
2. **Missing Value Handling:** Drops rows with missing Description fields (536,641 $\rightarrow$ 535,187 rows).
3. **Cancellation Filtering:** Excludes returned/cancelled orders where InvoiceNo starts with 'C' (535,187 $\rightarrow$ 525,936 rows).
4. **Data Validation:** Retains only valid transactions with strictly positive Quantity and UnitPrice (525,936 $\rightarrow$ 524,880 rows).
5. **Feature Engineering:** Computes line-item revenue (TotalSales = Quantity * UnitPrice) and logs total revenue.
6. **Automated Export:** Exports the cleaned dataset to data/processed/online_retail_cleaned.xlsx without index artifacts.

## Project Structure

```text
Excel-automation/
├── data/
│   ├── raw/                  # Raw input Excel files (excluded from Git)
│   └── processed/            # Cleaned Excel outputs (excluded from Git)
├── src/
│   └── cleaner.py            # Modular data cleaning and transformation functions
├── main.py                   # Entry point orchestrating loading, cleaning, and export
├── requirements.txt          # Project dependencies
└── .gitignore                # Git exclusion rules