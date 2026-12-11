import pandas as pd

df = pd.read_csv("train.csv", encoding="latin-1")

print(df.shape)
print(df.columns.tolist())
print(df.head())
print(df.info())
print(df.isnull().sum())
print("Duplicates:", df.duplicated().sum())
# Dates convert (dd/mm/yyyy format)
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)
df["Ship Date"] = pd.to_datetime(df["Ship Date"], dayfirst=True)

# Nulls & duplicates
print("\nNulls:\n", df.isnull().sum())
print("Duplicates:", df.duplicated().sum())

# Postal Code la nulls irundha fix
df = df.drop_duplicates()

# New columns
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month_name()

print("\nAfter cleaning:", df.shape)
print(df[["Order Date", "Year", "Month"]].head())
print("\nTotal Sales:", round(df["Sales"].sum(), 2))
print(df["Year"].value_counts().sort_index())
import matplotlib.pyplot as plt

# 1. Year-wise sales
yearly = df.groupby("Year")["Sales"].sum()
print("\nYearly Sales:\n", yearly.round(2))

# 2. Category-wise sales
cat = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
print("\nCategory Sales:\n", cat.round(2))
print((cat / cat.sum() * 100).round(1))

# 3. Region-wise sales
reg = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
print("\nRegion Sales:\n", reg.round(2))
print((reg / reg.sum() * 100).round(1))

# 4. Top 10 products
top10 = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Products:\n", top10.round(2))

# 5. Top 5 states
print("\nTop 5 States:\n", df.groupby("State")["Sales"].sum().sort_values(ascending=False).head(5).round(2))

# 6. Best month
month_order = ["January","February","March","April","May","June","July","August","September","October","November","December"]
monthly = df.groupby("Month")["Sales"].sum().reindex(month_order)
print("\nMonthly Sales:\n", monthly.round(2))

# Charts
def bar(series, title, fname, horizontal=False):
    plt.figure(figsize=(10, 6))
    ax = series.sort_values().plot(kind="barh" if horizontal else "bar", color="#2E75B6")
    plt.title(title)
    for c in ax.containers:
        ax.bar_label(c, fmt="%.0f", fontsize=8)
    plt.tight_layout()
    plt.savefig(fname, dpi=150)
    plt.close()

bar(yearly, "Year-wise Sales", "yearly_sales.png")
bar(cat, "Category-wise Sales", "category_sales.png")
bar(reg, "Region-wise Sales", "region_sales.png")
bar(top10, "Top 10 Products by Sales", "top10_products.png", horizontal=True)

plt.figure(figsize=(10, 5))
monthly.plot(marker="o", color="#2E75B6")
plt.title("Monthly Sales Trend")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_trend.png", dpi=150)
plt.close()