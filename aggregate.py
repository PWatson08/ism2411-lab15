import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/clean_sales.csv")
print(df.head())

print("--Exercise 1---")

print(df.groupby("region")["revenue"].sum().reset_index().sort_values("revenue", ascending=False)) #always reset index 


df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"]) #parse dates while reading csv

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
by_region["aov"] = by_region["revenue"] / by_region["order_id"] #calculating average order value
print(by_region.sort_values("aov", ascending=False))

by_region = (df.groupby("region")['revenue'].sum().reset_index().sort_values("revenue", ascending=False))
print(by_region)

plt.figure(figsize=(10, 5))
plt.bar(by_region['region'], by_region['revenue'], color = '#006747')
plt.title('Total Revenue by Region')
plt.ylabel('Revenue ($)')
plt.xlabel('Region')
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi = 150)
plt.show()

print("---Exercise 2---")

df["order_date"] = pd.to_datetime(df["order_date"]) #switch to datetime format
df["month"] = df["order_date"].dt.month #extract month from order_date
print(df.groupby("month")["revenue"].sum().sort_values(ascending=False).reset_index())

monthly = df.groupby("month")["revenue"].sum().reset_index().sort_values("month")
plt.figure(figsize=(10,5))
plt.plot(monthly['month'], monthly['revenue'], marker='o', color ="#006747")
plt.title('Total Revenue by Month')
plt.ylabel('Revenue ($)')
plt.xlabel('month')
plt.xticks(monthly['month'])
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

print("---Exercise 3---")

