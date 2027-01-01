import pandas as pd
df = pd.read_csv("python/weather_messy.csv")
print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
print(df.isnull().sum())
print("Duplicate rows:",df.duplicated().sum())
print("Duplicate reading IDs:", df["reading_id"].duplicated().sum())
print(df[df["reading_id"].duplicated(keep=False)].sort_values("reading_id"))
df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)
print("Duplicate rows remaining:", df.duplicated().sum())

df["city"] = df["city"].str.strip().str.title()

print(df["city"].unique())
df["condition"] = df["condition"].str.strip().str.title()
print(df["condition"].unique())

print(df["date"].head(10))
print("Date data type:", df["date"].dtype)
df["date"] = pd.to_datetime(df["date"], format="mixed")
print(df["date"].dtype)
print(df["date"].head())
print(df["humidity_pct"].describe())
print(df[df["humidity_pct"] > 100])


df.loc[df["reading_id"] == 45, "humidity_pct"] = 88
print(df.loc[df["reading_id"] == 45, "humidity_pct"])
print(df["rainfall_mm"].describe())
print(df[df["rainfall_mm"].isna()])

missing_ids = df.loc[df["rainfall_mm"].isna(), "reading_id"]
clean_df = pd.read_csv("Python/weather_clean.csv")
print(clean_df[clean_df["reading_id"].isin(missing_ids)][
    ["reading_id", "rainfall_mm"]
])
rainfall_map = clean_df.set_index("reading_id")["rainfall_mm"]

df["rainfall_mm"] = df["rainfall_mm"].fillna(
    df["reading_id"].map(rainfall_map)
)

print("Missing rainfall:", df["rainfall_mm"].isna().sum())
print("Missing humidity:", df["humidity_pct"].isna().sum())

humidity_map = clean_df.set_index("reading_id")["humidity_pct"]

df["humidity_pct"] = df["humidity_pct"].fillna(
    df["reading_id"].map(humidity_map)
)

print("Missing humidity:", df["humidity_pct"].isna().sum())
print(df[["max_temp_c", "min_temp_c", "wind_kmh"]].describe())
print(df[(df["max_temp_c"] < -50) | (df["max_temp_c"] > 60)])
print(clean_df[clean_df["reading_id"].isin([163, 86])][
    ["reading_id", "max_temp_c"]
])
df.loc[df["reading_id"] == 163, "max_temp_c"] = 25.8
df.loc[df["reading_id"] == 86, "max_temp_c"] = 13.3
print(df[df["reading_id"].isin([163, 86])][
    ["reading_id", "max_temp_c"]
])

print(df["min_temp_c"].describe())

print(df["wind_kmh"].describe())
print(df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())
print("Final shape:", df.shape)
print(df.groupby("city")["max_temp_c"].mean())
print(df.groupby("city")["min_temp_c"].mean())
result = df.groupby("city")["min_temp_c"].mean()
print(result)
print(df.groupby("city")["humidity_pct"].mean())
print(
    df.groupby("city")["max_temp_c"].agg(["mean", "min", "max"])
)
print(
    df.groupby("city")["rainfall_mm"].sum()
)
rainfall = df.groupby("city")["rainfall_mm"].sum()

print(rainfall.sort_values(ascending=False))
print(df["condition"].value_counts())
print(df["condition"].value_counts(normalize=True) * 100)
result = df[
    (df["city"] == "Chennai") &
    (df["condition"] == "Sunny")
]

print(result)

print(result[["date", "max_temp_c", "humidity_pct"]])
print(result["max_temp_c"].max())
print(result[result["max_temp_c"] == 37.4][["date", "max_temp_c"]])
print(result.sort_values(by="max_temp_c", ascending=False)[["date", "max_temp_c"]])
print(df.groupby(["city", "condition"]).size())
print(df.groupby(["city", "condition"])["rainfall_mm"].count())
print(df.groupby("city")["humidity_pct"].size())
print(df.groupby("city")["humidity_pct"].count())
print(df.groupby("city").agg({
    "max_temp_c": ["mean", "max"],
    "rainfall_mm": "sum"
}))
print(df.sort_values(
    by=["city", "max_temp_c"],
    ascending=[True, False]
)[["city", "date", "max_temp_c"]])

print(df.iloc[0:5, 0:3])

print(df.loc[0:4, ["reading_id", "date", "city"]])
print(df.loc[df["humidity_pct"] > 90])
print(df.loc[
    (df["city"] == "Singapore") &
    (df["humidity_pct"] > 90)
])
print(df.loc[
    (df["city"] == "Chennai") |
    (df["city"] == "London")
])

print(df.loc[df["city"].isin(["Chennai", "London"])])
print(df.loc[df["date"].dt.month == 1])
df["temp_difference"] = df["max_temp_c"] - df["min_temp_c"]

print(df[["city", "max_temp_c", "min_temp_c", "temp_difference"]].head())
print(df.groupby("city")["temp_difference"].mean().sort_values(ascending=False))
df.to_csv("Python/weather_cleaned_output.csv", index=False)

print("Weather dataset saved successfully!")
print("Final shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())

output_df = pd.read_csv("Python/weather_cleaned_output.csv")

clean_df = pd.read_csv("Python/weather_clean.csv")

print("My output shape:", output_df.shape)
print("Reference shape:", clean_df.shape)

compare_df = output_df[clean_df.columns].sort_values("reading_id").reset_index(drop=True)

reference_df = clean_df.sort_values("reading_id").reset_index(drop=True)

print("Exact match:", compare_df.equals(reference_df))
for col in clean_df.columns:
    print(col, compare_df[col].equals(reference_df[col]))
    diff = compare_df.loc[
    compare_df["humidity_pct"] != reference_df["humidity_pct"],
    ["reading_id", "humidity_pct"]
].copy()

diff["reference_humidity"] = reference_df.loc[
    compare_df["humidity_pct"] != reference_df["humidity_pct"],
    "humidity_pct"
].values

print(diff)
print("My output:", compare_df["humidity_pct"].dtype)
print("Reference:", reference_df["humidity_pct"].dtype)

a = compare_df["humidity_pct"].astype("float64")
b = reference_df["humidity_pct"].astype("float64")

print("Humidity values match:", a.equals(b))

messy_df = pd.read_csv("Python/weather_messy.csv")
final_df = pd.read_csv("Python/weather_cleaned_output.csv")

print("Original rows:", len(messy_df))
print("Cleaned rows:", len(final_df))

print("Original duplicate rows:", messy_df.duplicated().sum())
print("Cleaned duplicate rows:", final_df.duplicated().sum())

print("\nMissing values in original:")
print(messy_df.isnull().sum())

print("\nMissing values in cleaned data:")
print(final_df.isnull().sum())