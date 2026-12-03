# Self-Assessment Reflection
#
# 1. Which cleaning decision feels most ambiguous?
# Filling in missing values feels the most ambiguous because
# using the mean does not always represent what actually
# happened in a sale. I would want more information about
# the missing orders before making this decision with real data.
#
# 2. Would someone understand why I made each decision?
# Yes, my comments explain why I made each cleaning decision.
# I removed rows missing order IDs or dates because they are
# important for tracking orders. I filled missing quantities
# with the mean to keep the data usable. I removed duplicates
# and unrealistic quantities because they could affect the
# results. I kept negative revenue because it can represent
# customer returns.
#
# 3. What was the most important thing I noticed?
# I was surprised by how many problems were in the original
# dataset. There were missing values, incorrect dates, and
# unrealistic quantities. This showed me why cleaning data
# is important before analyzing it.

import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

print("Raw shape:", df.shape)

# Inspect column types and missing values
df.info()

# Print missing values for each column
print("\nMissing values:")
print(df.isnull().sum())
# Data Quality Issues:
# 1. Order ID has 31 missing values.
# 2. Order Date has 25 missing values.
# 3. Customer ID has 362 missing values, which is about 7.5% of the data.
# 4. Quantity Sold has 94 missing values.
# 5. Region has 111 missing values.

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Print the updated column names
print("\nUpdated column names:")
print(df.columns.tolist())

# Handle missing values

# Fill missing quantity_sold values with the column mean
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# Drop rows missing essential order information
df = df.dropna(subset=["order_id", "order_date"])

# Print the dataset shape after handling missing values
print("\nShape after handling missing values:", df.shape)

# Check remaining missing values
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Convert order_date to datetime
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

# Count dates that could not be converted
print("\nInvalid dates:", df["order_date"].isna().sum())

# Clean unit_price by removing dollar signs and commas
df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.replace("-", "-", regex=False)
)

# Convert unit_price to a number
df["unit_price"] = df["unit_price"].str.replace(" ", "", regex=False).astype(float)

# Convert quantity_sold to an integer
df["quantity_sold"] = df["quantity_sold"].round().astype(int)

# Calculate revenue
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

# Print the data types
print("\nData types after conversion:")
print(df.dtypes)

# Check for duplicate rows
print("\nDuplicate rows:", df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Print the updated dataset shape
print("\nShape after removing duplicates:", df.shape)

# Check summary statistics
print("\nSummary statistics:")
print(df.describe())

# The negative revenue values may look unusual, but they represent
# customer returns, so they should be kept in the dataset.
#
# The maximum quantity of 9,999 is unrealistic and is a placeholder
# value, not a real sale. These rows are removed because they would
# make the sales analysis inaccurate.

# Remove placeholder values in quantity_sold
df = df[df["quantity_sold"] != 9999]

# Remove rows with invalid dates
df = df.dropna(subset=["order_date"])

# Print final shape
print("\nShape after removing unusual values:", df.shape)

# Save the cleaned dataset
df.to_csv("data/clean_sales.csv", index=False)

print("\nCleaned dataset saved successfully!")

# Reload the cleaned dataset
cleaned_df = pd.read_csv("data/clean_sales.csv")

# Check the reloaded dataset
print("\nReloaded dataset shape:", cleaned_df.shape)
print("\nReloaded data types:")
print(cleaned_df.dtypes)

# Reload with the date column parsed correctly
cleaned_df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print("\nData types after parsing dates:")
print(cleaned_df.dtypes)
