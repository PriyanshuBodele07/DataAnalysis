import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# 1. LOAD DATA
# -----------------------------
df = pd.read_excel("sales_data_1000_records.xlsx")

# -----------------------------
# 2. CLEAN DATA
# -----------------------------
df.columns = df.columns.str.strip()

df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")

df = df.dropna()

# -----------------------------
# 3. FEATURE ENGINEERING
# -----------------------------
df["Total Sales"] = df["Price"] * df["Quantity"]

# -----------------------------
# 4. BASIC INFO
# -----------------------------
print("----- Dataset Info -----")
print(df.info())

print("\n----- Summary Stats -----")
print(df.describe())

# -----------------------------
# 5. PRODUCT ANALYSIS
# -----------------------------
product_sales = df.groupby("Product")["Total Sales"].sum().sort_values(ascending=False)
product_quantity = df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)

print("\n----- Product Wise Revenue -----")
print(product_sales)

print("\n----- Product Wise Quantity -----")
print(product_quantity)

# -----------------------------
# 6. VISUALIZATIONS
# -----------------------------

# Bar Chart (Revenue by Product)
plt.figure()
sns.barplot(x=product_sales.index, y=product_sales.values)
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.show()

# Pie Chart (Revenue Distribution)
plt.figure()
product_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Revenue Distribution by Product")
plt.ylabel("")
plt.show()

# Histogram (Price Distribution)
plt.figure()
sns.histplot(df["Price"], bins=20)
plt.title("Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.show()

# Scatter Plot (Price vs Quantity)
plt.figure()
sns.scatterplot(x="Price", y="Quantity", data=df)
plt.title("Price vs Quantity")
plt.xlabel("Price")
plt.ylabel("Quantity")
plt.show()

# Heatmap (Correlation)
plt.figure()
corr = df.corr(numeric_only=True)
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Matrix")
plt.show()