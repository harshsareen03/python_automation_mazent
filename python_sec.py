import pandas as pd

# Read from CSV
df = pd.read_csv("data.csv")
print(df.head())

# Modify the data
df["Total"] = df["Quantity"] * df["Price"]

# Save to Excel
df.to_excel("weekly_report.xlsx", index=False, engine="openpyxl")