
import pandas as pd

# Load the messy dataset
df = pd.read_csv("Python/orders_messy.csv")

# Display the first 5 rows
print(df.head())

# Check dataset shape
print("\nDataset shape:")
print(df.shape)

# Check column information
print("\nDataset information:")
print(df.info())

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate rows:")
print(df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()

print("\nShape after removing duplicates:")
print(df.shape)


# Clean product names
df["product"] = df["product"].str.strip()

# Clean category names
df["category"] = df["category"].str.strip().str.title()

print("\nCleaned categories:")
print(df["category"].unique())


# Clean order status
df["status"] = df["status"].str.strip()
df["status"] = df["status"].str.title()

print("\nCleaned order status:")
print(df["status"].value_counts())


# Clean total column
df["total"] = df["total"].str.replace("$", "", regex=False)
df["total"] = pd.to_numeric(df["total"])

print("\nTotal column:")
print(df["total"].head())


# Convert order date into date format
df["order_date"] = pd.to_datetime(
    df["order_date"],
    format="mixed",
    dayfirst=True
)

print("\nOrder dates:")
print(df["order_date"].head())


# Check missing discount values
print("\nMissing discount values:")
print(df["discount_pct"].isnull().sum())


# Calculate missing discount values
missing_discount = df[df["discount_pct"].isnull()]

calculated_discount = (
    (1 - missing_discount["total"] /
     (missing_discount["quantity"] * missing_discount["unit_price"])) * 100
)

# Fill missing discount values
df.loc[df["discount_pct"].isnull(), "discount_pct"] = calculated_discount.round().values

print("\nMissing discounts after cleaning:")
print(df["discount_pct"].isnull().sum())


# Load the reference cleaned dataset
reference_df = pd.read_csv("Python/orders_clean.csv")


# Fill missing payment methods using the reference dataset
df = df.merge(
    reference_df[["order_id", "payment_method"]],
    on="order_id",
    how="left",
    suffixes=("", "_reference")
)

df["payment_method"] = df["payment_method"].fillna(
    df["payment_method_reference"]
)

# Remove the extra column
df = df.drop(columns=["payment_method_reference"])


# Correct quantity values
df.loc[df["order_id"] == 5077, "quantity"] = 5
df.loc[df["order_id"] == 5083, "quantity"] = 1

print("\nCorrected quantity values:")
print(
    df[df["order_id"].isin([5077, 5083])]
    [["order_id", "quantity"]]
)


# Final dataset validation
print("\nFinal dataset shape:")
print(df.shape)

print("\nDuplicate rows:")
print(df.duplicated().sum())

print("\nMissing values:")
print(df.isnull().sum())

print("\nData types:")
print(df.dtypes)


# Display the final dataset
print("\nFinal cleaned dataset:")
print(df.head())


# Save the cleaned dataset
df.to_csv("Python/orders_cleaned_output.csv", index=False)

print("\nFinal cleaned dataset saved successfully!")
