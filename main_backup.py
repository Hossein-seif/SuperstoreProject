import pandas as pd
import matplotlib.pyplot as plt
df =pd.read_csv(
    "Superstore.csv",
    encoding="latin1"
)

#cleaning
df = df.drop_duplicates()

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    dayfirst=True
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    dayfirst=True
)

#feature Engineering

df["Month"] = df["Order Date"].dt.month

df["Year"] = df["Order Date"].dt.year

df["Profit Margin"] = (
    df["Profit"] /
    (df["Sales"] + 1)
)

print(df[[
    "Order Date",
    "Month",
    "Year",
    "Sales",
    "Profit",
    "Profit Margin"
]].head())

print("\n")

monthly_sales = df.groupby(
    ["Year", "Month"]
)["Sales"].sum()

print(monthly_sales.head(15))
monthly_sales = (
    df.groupby(["Year","Month"])["Sales"]
    .sum()
    .reset_index()
)

plt.figure(figsize=(12,5))

plt.plot(
    range(len(monthly_sales)),
    monthly_sales["Sales"],
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month Index")
plt.ylabel("Sales")

plt.grid(True)

plt.show()