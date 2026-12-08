import pandas as pd

def generate_summary_tables(df: pd.DataFrame):
    sales_by_country= (
        df.groupby("Country", as_index= False)
        .agg(
            TotalRevenue=("TotalSales", "sum"),
            TotalOrders=("InvoiceNo", "nunique"),
            TotalUnits=("Quantity", "sum")
        )
        .sort_values(by="TotalRevenue", ascending=False)
    )
    top_products=(
        df.groupby(["StockCode", "Description"], as_index=False)
        .agg(TotalRevenue=("TotalSales", "sum"),
             TotalQuantitySold=("Quantity", "sum"),
        )
        .sort_values(by="TotalRevenue", ascending=False)
        .head(20)
    )

    df_temp=df.copy()
    df_temp["InvoiceDate"]=pd.to_datetime(df_temp["InvoiceDate"])
    df_temp["YearMonth"]=df_temp["InvoiceDate"].dt.to_period("M").astype(str)

    monthly_trend=(
        df_temp.groupby("YearMonth", as_index=False)
        .agg(
            TotalRevenue=("TotalSales", "sum"),
            TotalOrders=("InvoiceNo", "nunique"),
        )
    .sort_values(by="YearMonth")
    )
    return{
        "Cleaned_Data": df,
        "Sales_by_Country": sales_by_country,
        "Top_20_Product": top_products,
        "Monthly_Trend": monthly_trend,
    }
def export_multi_sheet_excel(sheets, output_path):
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        for sheet_name, data in sheets.items():
            data.to_excel(writer, sheet_name=sheet_name, index=False)
    print(f"Multi-sheet report saved successfully to : {output_path}")