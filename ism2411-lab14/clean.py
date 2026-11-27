# Reflection:
# 1. The most unclear cleaning decision is really deciding between the 3. IT is tough to decide whether a missing value is the issue or if it is a data entry error.
# 2. MY comments may not be super specific so it can be confusing to some and I probably could specify it better.
# 3. The gap between the mean and median surprised me when running describe().

import pandas as pd

print("--- Exercise 1 ---")
df = pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())
# Date columns may be stored as an object rather than using times.
# Date colums also have missing values that break the row level tracking if it isnt fixed.
# Descriptive colums have missing values too.

print("--- Exercise 2 ---")
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_", regex=False)
print(df.columns.tolist())

print("--- Exercise 3 ---")
shape_before = df.shape
df = df.dropna(subset=["order_id", "order_date"])
numeric_cols_to_fill = df.select_dtypes(include="number").columns
for col in numeric_cols_to_fill:
    if 0 < df[col].isnull().sum() < 50:
        df[col] = df[col].fillna(df[col].mean())
print(shape_before)
print(df.shape)
print(df.isnull().sum())

print("--- Exercise 4 ---")
nat_count_before_drop = pd.to_datetime(df["order_date"], errors="coerce").isna().sum()
print(nat_count_before_drop)
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df = df.dropna(subset=["order_date"])
df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
    .astype(float)
)
df["quantity_sold"] = df["quantity_sold"].astype("Int64")
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

print("--- Exercise 5 ---")
dup_count = df.duplicated().sum()
print(dup_count)
if dup_count > 0:
    df = df.drop_duplicates()
print(df.shape)

print("--- Exercise 6 ---")
print(df.describe(include="all"))
df = df[df["quantity_sold"] != 9999]
print(df.shape)

print("--- Exercise 7 ---")
output_path = "data/clean_sales.csv"
df.to_csv(output_path, index=False)
print(output_path)
print("Final Shape:", df.shape)
df_reloaded_raw = pd.read_csv(output_path)
df_reloaded_raw.info()
df_reloaded_parsed = pd.read_csv(output_path, parse_dates=["order_date"])
print(df_reloaded_parsed.info())