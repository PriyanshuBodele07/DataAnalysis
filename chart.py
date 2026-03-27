import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("sales_data_1000_records.xlsx")

df["total_sales"] = df["Quantity"] * df["Price"]

product_quantity = df.groupby("Product")["Quantity"].sum()
plt.figure()

product_quantity.plot(kind = "bar" )

plt.title("Total Quantity sold by Product")
plt.xlabel("product")
plt.ylabel("Quantity sold")
plt.show()