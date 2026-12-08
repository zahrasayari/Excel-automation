import pandas as pd
from src.cleaner import load_and_clean_step1
RAW_FILE="C:/Users/sahar/project4-excel-automation/data/raw/online_retail_raw.xlsx"
df_clean= load_and_clean_step1(RAW_FILE)
PROCEESSED_FILE="C:/Users/sahar/project4-excel-automation/data/processed/online_retail_cleaned.xlsx"
df_clean.to_excel(PROCEESSED_FILE, index= False)
print("Cleaned file saved successfully!")

from src.reporter import generate_summary_tables, export_multi_sheet_excel
summary_sheets= generate_summary_tables(df_clean)
export_multi_sheet_excel(summary_sheets, "C:/Users/sahar/project4-excel-automation/data/processed/final_report.xlsx")