# Automated Retail Sales ETL & Excel Reporting Pipeline

An end-to-end Python data engineering pipeline that processes over 540,000 retail transactions, cleans raw data, generates multi-sheet business intelligence summaries, and applies automated corporate Excel styling.

## Project Structure

''' text 

project4-excel-automation/
├── data/
│   ├── raw/                  # Raw dataset (online_retail_raw.xlsx)
│   └── processed/            # Cleaned data & formatted multi-sheet Excel reports
├── src/
│   ├── cleaner.py            # Data cleaning & revenue calculation module
│   └── reporter.py           # Aggregation & openpyxl Excel styling module
├── main.py                   # Pipeline entry point
└── README.md                 # Project documentation

''''


## Key Features
- **Automated Data Cleaning (src/cleaner.py):** Removes duplicate rows, handles missing product descriptions, filters out cancelled orders and non-positive quantities/prices, and computes total transaction revenue.
- **Multi-Sheet Business Reporting (src/reporter.py):** Aggregates cleaned transactions into executive summary sheets (Cleaned_Data, Sales_by_Country, Top_20_Products, and Monthly_Trend).
- **Corporate Excel Formatting:** Uses openpyxl to style header rows, freeze top panes, auto-fit column widths, align cell values, and apply financial currency ($#,##0.00) and integer (#,##0) number formats.

## Tech Stack
- **Language:** Python 3
- **Libraries:** pandas, openpyxl
- **Version Control:** Git & GitHub

## How to Run
1. Install dependencies:
   pip install pandas openpyxl

2. Place the raw dataset inside data/raw/online_retail_raw.xlsx.
3. Execute the pipeline:
   python main.py



