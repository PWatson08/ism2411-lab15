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

avg_month = monthly["revenue"].mean()
peak_month = monthly["revenue"].max()
print("Average month:", avg_month)
print("Peak month:", peak_month)
print("Percent above average:", (peak_month - avg_month) / avg_month * 100)

print("---Exercise 3---")

print("Median order size:", df["revenue"].median())
print("Mean order size:", df["revenue"].mean())

plt.figure(figsize=(10,5))
plt.hist(df["revenue"], bins=20, color ="#006747", edgecolor="white")
plt.title('Distribution of Order Size')
plt.xlabel('Order Revenue ($)')
plt.ylabel('Number of Orders')
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

#The Distribution is right skewed, meaning the business analyst should choose the median, which is less affected by outlying numbers.

print("---Exercise 4---")

#Question: How does Electronics revenue vary by month?
#Line chart will best show the monthly trend similar to previous exercise

electronics = df[df["product_category"] == "Electronics"]
elec_monthly = electronics.groupby("month")["revenue"].sum().reset_index().sort_values("month")
print(elec_monthly)

plt.figure(figsize=(10,5))
plt.plot(elec_monthly["month"], elec_monthly["revenue"], marker = "o", color = "#006747")
plt.title("Monthly Electronics Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(elec_monthly["month"])
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

print("---Exercise 5---")
import seaborn as sns
plt.figure(figsize=(10,5))
sns.barplot(data= by_region, x ="region", y = "revenue", color = "#006747")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.show()
#Difference from matplotlib = I observed that it is a lot easier to enter the info, you just put "data =" or "x =". To me, this is a lot simpler.

print("---Exercise 6---")

region_stats = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
region_stats["aov"] = region_stats["revenue"] / region_stats["order_id"]
print(region_stats.sort_values("aov", ascending=False))

#Most orders: South
#Highest aov: North

#NOT WORKING IN JUPYTER, so not going to do exercist 7

#Reflection

#Look at each of your four charts. If someone who had never seen this dataset looked at them for 10 seconds, could they state the key finding? If not, what needs to change — the chart type, the labels, or the title?
#If someone who has never seen these datasets before was given them, I think they'd be able to state the key finding. 
#Each dataset was sorted in a specific way that made the key finding stick out like a sore thumb. Whether that be the descending order or the peaks in a line at certain months

#The capstone requires you to state your findings as numbers with context: "Region X drove $Y in revenue, which is Z% above the average." Practice writing that sentence for each of your three required charts.
#South drove $596,256 in revenue, which is about 28% above the average region.
#December drove $199,684 in revenue, which is around 26.5% above the average.

#This lab is the capstone dress rehearsal. What felt difficult or unclear? Note it now — the capstone is a longer version of exactly this workflow, and Module 16 gives you dedicated time to finish.
#The only thing that sort of confused me was the seaborn section because I was not familiar with it. Everything else made sense to me.