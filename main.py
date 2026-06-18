import pandas as pd
import matplotlib.pyplot as plt
from data_loader import DataLoader
from data_cleaner import DataCleaner
#استفاده از کلاس‌ها برای لود و تمیز کردن
loader = DataLoader()
df = loader.load_csv("Superstore.csv")
loader.validate_schema()

cleaner=DataCleaner(df)
df=cleaner.clean()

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

monthly_sales=df.groupby(
    ["Year","Month"]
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
top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products:")
print(top_products)

plt.figure(figsize=(12,6))

top_products.plot(kind="bar")

plt.title("Top 10 Products by Sales")
plt.xlabel("Product")
plt.ylabel("Sales")

plt.tight_layout()

plt.show()

# Sales by Region Analysis

region_sales = (
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales By Region:")
print(region_sales)

plt.figure(figsize=(8,5))

region_sales.plot(
    kind="bar"
)

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.show()

# Category Analysis

category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales By Category:")
print(category_sales)

plt.figure(figsize=(8,5))

category_sales.plot(
    kind="bar"
)

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.show()

# linear Regression

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

X = df[["Quantity", "Discount"]]

y = df["Sales"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()

model.fit(X_train, y_train)

predictions = model.predict(X_test)

mse = mean_squared_error(
    y_test,
    predictions
)

print("\nLinear Regression MSE:")
print(mse)

print("\nModel Coefficients:")
print(model.coef_)

print("\nModel Intercept:")
print(model.intercept_)

#knn classification

from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix

df["Target"] = (
    df["Profit"] > 0
).astype(int)

X = df[[
    "Sales",
    "Quantity",
    "Discount"
]]

y = df["Target"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

knn = KNeighborsClassifier(
    n_neighbors=5
)

knn.fit(
    X_train,
    y_train
)

pred = knn.predict(
    X_test
)

accuracy = accuracy_score(
    y_test,
    pred
)

cm = confusion_matrix(
    y_test,
    pred
)

print("\nKNN Accuracy:")
print(accuracy)

print("\nConfusion Matrix:")
print(cm)