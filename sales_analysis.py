import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data set

df = pd.read_excel("sales_data_1000_records.xlsx")

# clean Data

df.columns = df.columns.str.strip()

df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df.dropna()

df["total_sales"] = df["Price"]*df["Quantity"]
print("----- Dataset Info -----")
print(df.info())

print("/n --------Summary------")
print(df.describe())