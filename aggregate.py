
# ISM2411 Lab 15 — Aggregate & Chart
# Name: Aaron Zusman

# IMPORT LIBRARIES
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# LOAD THE DATASET
df = pd.read_csv("data/clean_sales.csv")


# EXERCISE 1 — REVENUE BY REGION
# Business question: Which region generates the most revenue?

revenue_by_region = df.groupby("region")["revenue"].sum().reset_index()
revenue_by_region = revenue_by_region.sort_values(
    by="revenue", ascending=False
)

print("\nRevenue by Region:")
print(revenue_by_region)

plt.figure(figsize=(10, 6))
sns.barplot(
    data=revenue_by_region,
    x="region",
    y="revenue",
    color="steelblue"
)

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# Seaborn creates a cleaner default chart style with less formatting code.

top_region = revenue_by_region.iloc[0]
print(f"\n{top_region['region']} generated the highest revenue "
      f"at ${top_region['revenue']:,.2f}.")


# EXERCISE 2 — MONTHLY REVENUE TREND
# Business question: Which month generated the most revenue?

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum()
monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)

average_revenue = monthly_revenue.mean()
peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()

percentage_above_average = (
    (peak_revenue - average_revenue) / average_revenue
) * 100

print("\nMonthly Revenue:")
print(monthly_revenue)

print(f"\nPeak month: Month {peak_month}")
print(f"Peak revenue: ${peak_revenue:,.2f}")
print(f"Average monthly revenue: ${average_revenue:,.2f}")
print(f"Percentage above average: {percentage_above_average:.2f}%")

plt.figure(figsize=(10, 6))
plt.plot(monthly_revenue.index, monthly_revenue.values,
         marker="o", color="darkgreen")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

print(f"\nMonth {peak_month} had the highest revenue at "
      f"${peak_revenue:,.2f}, which is "
      f"{percentage_above_average:.2f}% above the monthly average.")


# EXERCISE 3 — ORDER SIZE DISTRIBUTION
# Business question: What does a typical order look like?

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()
skewness = df["revenue"].skew()

print("\nOrder Size Distribution:")
print(f"Mean order revenue: ${mean_order:,.2f}")
print(f"Median order revenue: ${median_order:,.2f}")

plt.figure(figsize=(10, 6))
plt.hist(df["revenue"], bins=20, color="orange", edgecolor="black")
plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

if skewness > 0.1:
    print("\nThe distribution is right-skewed. A few larger orders "
          "pull the mean upward, so the median may better represent "
          "a typical order.")
elif skewness < -0.1:
    print("\nThe distribution is left-skewed. A few smaller orders "
          "pull the mean downward, so the median may better represent "
          "a typical order.")
else:
    print("\nThe distribution is approximately symmetric. "
          "The mean and median should be relatively close.")


# EXERCISE 4 — CUSTOM BUSINESS QUESTION
# Business question: Which region has the highest average revenue per order?
# A horizontal bar chart makes it easy to compare the regions.

average_by_region = df.groupby("region")["revenue"].mean().sort_values(
    ascending=False
)

print("\nAverage Revenue per Order by Region:")
print(average_by_region)

plt.figure(figsize=(10, 6))
plt.barh(average_by_region.index, average_by_region.values, color="purple")
plt.title("Average Revenue per Order by Region")
plt.xlabel("Average Revenue ($)")
plt.ylabel("Region")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

best_average_region = average_by_region.idxmax()
best_average_value = average_by_region.max()

print(f"\n{best_average_region} has the highest average "
      f"revenue per order at ${best_average_value:,.2f}.")


# EXERCISE 6 — MULTIPLE AGGREGATIONS
# Business question: Which region has the most orders and highest average order value?

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
).reset_index()

# Calculate average order value
region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("\nMultiple Aggregations by Region:")
print(region_summary)

# Find the region with the most orders
most_orders = region_summary.loc[
    region_summary["order_count"].idxmax()
]

# Find the region with the highest average order value
highest_aov = region_summary.loc[
    region_summary["average_order_value"].idxmax()
]

print(f"\n{most_orders['region']} has the most orders "
      f"with {most_orders['order_count']} orders.")

print(f"{highest_aov['region']} has the highest average order value "
      f"at ${highest_aov['average_order_value']:,.2f}.")

# Answer: The regions identified above have the most orders
# and the highest average order value, respectively.

# SELF-ASSESSMENT

# 1. The four charts show the main findings, but some could be
# improved with clearer labels and more specific titles.
# Adding dollar formatting would also make the charts easier to read.

# 2. The South region generated $605,454.95 in revenue, making it
# the highest performing region by total revenue.
# December generated $199,684.11, which was 26.48% abve the
# average monthly revenue of $157,883.43.
# The order revenue distribution was right skewed, with a mean
# of $409.32 and a mediaof $144.99.

# 3. The most difficult part was working with the different
# chart types and making sure everything saved correctly.
# Understanding how to group the data and calculate averages
# also took some practice. This lab helped me getmore comfortable
# using Python to analyze data and create charts.
