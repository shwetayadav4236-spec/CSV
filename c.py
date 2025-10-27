import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def main():
 file_path = "data/raw/sales_data.csv"
 df = pd.read_csv(file_path)
 print("Data loaded. First 5 rows:")
 print(df.head())

 print("\nData info:")
 print(df.info())
 print("\nMissing values per column:")
 print(df.isnull().sum())
 print("\nSummary statistics for numeric columns:")
 print(df.describe())

 if "Date" in df.columns:
 df["Date"] = pd.to_datetime(df["Date"])
 df = df.dropna().reset_index(drop=True)

 if "Date" in df.columns:
 df["Year"] = df["Date"].dt.year
 df["Month"] = df["Date"].dt.month

 if "Region" in df.columns and "Sales" in df.columns:
 sales_by_region = df.groupby("Region")["Sales"].sum().reset_index().sort_values(by="Sales", ascending=False)
 print("\nTotal Sales by Region:")
 print(sales_by_region)

 if "Product" in df.columns and "Sales" in df.columns:
 sales_by_product = df.groupby("Product")["Sales"].sum().reset_index().sort_values(by="Sales", ascending=False)
 print("\nTotal Sales by Product:")
 print(sales_by_product)

 if "Region" in df.columns and "Quantity" in df.columns:
 avg_qty_region = df.groupby("Region")["Quantity"].mean().reset_index().sort_values(by="Quantity", ascending=False)
 print("\nAverage Quantity Sold by Region:")
 print(avg_qty_region)

 if "Date" in df.columns and "Sales" in df.columns:
 sales_over_time = df.groupby("Date")["Sales"].sum().reset_index()
 print("\nSales Over Time (sample):")
 print(sales_over_time.head())

 sales_monthly = df.groupby(["Year","Month"])["Sales"].sum().reset_index()
 sales_monthly["YearMonth"] = sales_monthly["Year"].astype(str) + "-" + sales_monthly["Month"].astype(str).str.zfill(2)
 print("\nMonthly Sales (sample):")
 print(sales_monthly.head())

 sns.set_style("whitegrid")
 plt.rcParams["figure.figsize"] = (10, 6)

 if "sales_by_region" in locals():
 plt.figure()
 sns.barplot(data=sales_by_region, x="Region", y="Sales", palette="viridis")
 plt.title("Total Sales by Region")
 plt.xlabel("Region")
 plt.ylabel("Sales")
 plt.xticks(rotation=45)
 plt.tight_layout()
 plt.show()

 if "sales_by_product" in locals():
 plt.figure()
 plt.pie(sales_by_product["Sales"], labels=sales_by_product["Product"], autopct="%1.1f%%", startangle=140)
 plt.title("Sales Distribution by Product")
 plt.axis("equal")
 plt.tight_layout()
 plt.show()

 if "sales_over_time" in locals():
 plt.figure()
 plt.plot(sales_over_time["Date"], sales_over_time["Sales"], marker="o", linestyle="-", color="b")
 plt.title("Daily Sales Over Time")
 plt.xlabel("Date")
 plt.ylabel("Sales")
 plt.grid(True)
 plt.tight_layout()
 plt.show()

 if "sales_monthly" in locals():
 plt.figure()
 plt.plot(sales_monthly["YearMonth"], sales_monthly["Sales"], marker="o", linestyle="-", color="r")
 plt.title("Monthly Sales Trend")
 plt.xlabel("Year-Month")
 plt.ylabel("Sales")
 plt.xticks(rotation=45)
 plt.tight_layout()
 plt.show()

 print("\n--- Insights & Summary ---")
 if "sales_by_region" in locals():
 top_region = sales_by_region.iloc[0]
 print(f"Top Region by Sales: {top_region['Region']} with {top_region['Sales']:.2f}")
 if "sales_by_product" in locals():
 top_product = sales_by_product.iloc[0]
 print(f"Top Product by Sales: {top_product['Product']} with {top_product['Sales']:.2f}")
 print("You may consider further analysis such as: seasonal trends, region-product cross analysis, etc.")

 try:
 sales_by_region.to_csv("data/processed/sales_by_region.csv", index=False)
 sales_by_product.to_csv("data/processed/sales_by_product.csv", index=False)
 print("Aggregated CSVs saved to data/processed/")
 except Exception as e:
 print("Could not save processed CSVs:", e)

 try:
 plt.figure()
 sns.barplot(data=sales_by_region, x="Region", y="Sales", palette="viridis")
 plt.title("Total Sales by Region")
 plt.xlabel("Region")
 plt.ylabel("Sales")
 plt.xticks(rotation=45)
 plt.tight_layout()
 plt.savefig("output/figures/total_sales_by_region.png")
 print("Figure saved to output/figures/total_sales_by_region.png")
 except Exception as e:
 print("Could not save figure:", e)

if __name__ == "__main__":
 main()