import pandas as pd 
def load_and_clean_step1(file_path: str):
    df=pd.read_excel(file_path, sheet_name="Online Retail")
    print("Initial row count:", len(df))

    df= df.drop_duplicates()
    print("Row count after removing duplicates:", len(df))

    df= df.dropna(subset=["Description"])
    print("Row count after dropping missing Descriptions:", len(df))

    df=df[~df["InvoiceNo"].astype(str).str.startswith("C")]
    print("Row count after removing cancelled order:", len(df))

    df=df[(df["Quantity"] > 0) & df["UnitPrice"] > 0]
    print("Row count after keeping posetive Quantity and Price:", len(df))

    df["Total Sales"]= df["Quantity"] * df["UnitPrice"]
    print("Total revenue calculated:", round(df["Total Sales"].sum(),2))
    return df