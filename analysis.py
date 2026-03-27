import pandas as pd

df = pd.read_excel("sales_data_1000_records.xlsx")
print("-----Data Info-----")

# 3 show first 5 rows of the data
print("\n-- First Five Rows ---")
print(df)

# create total sales column
# city = df.City
df["total_sales"] = df.Quantity*df.Price
groupedbyProduct_Sales = df.groupby("Product").total_sales.max()
print(groupedbyProduct_Sales) 
# df["total_sales"] is to create new column
# print("\n Dataset with totalsales")

# groupedSales = df.groupby("City").total_sales
# print(groupedSales.sum())