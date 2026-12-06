import pandas as pd
from src.cleaner import load_and_clean_step1
RAW_FILE="/project4-excel-automation/data/raw/online_retail_raw.xlsx"
df_clean= load_and_clean_step1(RAW_FILE)
PROCEESSED_FILE="/project4-excel-automation/data/processed/online_retail_cleaned.xlsx"
df_clean.to_excel(PROCEESSED_FILE, index= False)
print("Cleaned file saved successfully!")