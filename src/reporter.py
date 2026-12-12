import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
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

def format_excel_report(file_path):
    wb=load_workbook(file_path)
    header_fill= PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    header_font=Font(color="FFFFFF", bold=True, size=11)
    for sheet_name in wb.sheetnames:
        ws=wb[sheet_name]
        ws.freeze_panes= "A2"
        for cell in ws[1]:
            cell.fill=header_fill
            cell.font=header_font
            cell.alignment= Alignment(horizontal="center", vertical="center")
        for col in ws.columns:
            col_letter=col[0].column_letter
            header_text=str(col[0].value)
            max_length=len(header_text)
            for cell in col[1:]:
                cell.alignment= Alignment(horizontal= "center")
                val_len=len(str(cell.value)) if cell.value is not None else 0
                if val_len > max_length:
                    max_length= val_len
                if any(word in header_text for word in ["Revenue", "Sales", "Price"]):
                    cell.number_format= "$#,##0.00"
                elif any(word in header_text for word in ["Quantity", "Orders", "Units"]):
                    cell.number_format= "#,##0"
            ws.column_dimensions[col_letter].width= max(max_length + 5, 18) if "Date" in header_text else max_length +5 
    wb.save(file_path)
    print(f"Excel report formatted professionally: {file_path}")            
            


