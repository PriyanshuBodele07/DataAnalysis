import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("sales_data_1000_records.xlsx")

df["total_sales"] = df["Quantity"]*df["Price"]

product_sales = df.groupby("Product")["total_sales"].sum()
plt.figure()

product_sales.plot(kind= "pie" , autopct = "%1.1f%%")

plt.title("Sales Distribution by Product")
plt.ylabel("")
plt.show()