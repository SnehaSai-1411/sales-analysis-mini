import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

import pandas as pd

df = pd.read_csv("../data/superstore.csv")

print(df.columns)
print(df.head())
print("FIRST 5 ROWS")
print(df.head())

print("\nCOLUMNS")
print(df.columns)

print("\nINFO")
print(df.info())

# -------------------
# Sales by Category
# -------------------
if 'Category' in df.columns:
    category_sales = df.groupby('Category')['Sales'].sum()

    plt.figure()
    category_sales.plot(kind='bar')
    plt.title('Sales by Category')
    plt.tight_layout()
    plt.savefig('../visuals/category_sales.png')
    plt.show()

# -------------------
# Profit by Region
# -------------------
if 'Region' in df.columns:
    region_profit = df.groupby('Region')['Profit'].sum()

    plt.figure()
    sns.barplot(x=region_profit.index, y=region_profit.values)
    plt.title('Profit by Region')
    plt.tight_layout()
    plt.savefig('../visuals/region_profit.png')
    plt.show()

print("DONE ✔")
import numpy as np

df['Profit'] = df['Sales'] * np.random.uniform(-0.2, 0.3, size=len(df))
df['Profit_Range'] = pd.cut(
    df['Profit'],
    bins=[-1000, -500, 0, 500, 1000, 5000],
    labels=['Huge Loss', 'Loss', 'Low Profit', 'Medium Profit', 'High Profit']
)
df['Profit_Range'].value_counts().plot(kind='bar')
plt.title("Profit Range Distribution")
plt.show()

import matplotlib.pyplot as plt

df['Profit_Range'] = pd.cut(
    df['Profit'],
    bins=[-1000, -500, 0, 500, 1000, 5000],
    labels=['Huge Loss', 'Loss', 'Low Profit', 'Medium Profit', 'High Profit']
)

df['Profit_Range'].value_counts().sort_index().plot(kind='bar')
plt.title("Profit Range Distribution")
plt.xlabel("Profit Category")
plt.ylabel("Count")
plt.tight_layout()

plt.savefig("profit_range.png")
plt.show()

df.groupby("Category")["Profit"].sum().plot(kind="bar")
plt.title("Profit by Category")
plt.show()

df.groupby("Category")[["Sales","Profit"]].sum().plot(kind="bar")
plt.title("Sales vs Profit")
plt.show()

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../data/superstore.csv")

df['Profit_Range'] = pd.cut(
    df['Profit'],
    bins=[-10000, -500, 0, 500, 1000, 10000],
    labels=['Huge Loss', 'Loss', 'Low Profit', 'Medium Profit', 'High Profit']
)

print(df['Profit_Range'].value_counts())

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../data/superstore.csv")

df['Profit_Range'] = pd.cut(
    df['Profit'],
    bins=[-10000, -500, 0, 500, 1000, 10000],
    labels=['Huge Loss', 'Loss', 'Low Profit', 'Medium Profit', 'High Profit']
)

print(df['Profit_Range'].value_counts())

df.groupby("Category")["Profit"].sum().plot(kind="bar")

plt.title("Profit by Category")
plt.ylabel("Profit")
plt.tight_layout()

plt.savefig("profit_by_category.png")
plt.show()

df.groupby("Category")[["Sales", "Profit"]].sum().plot(kind="bar")

plt.title("Sales vs Profit by Category")
plt.tight_layout()

plt.savefig("sales_vs_profit.png")
plt.show()