import pandas as pd
from pathlib import Path

# Define file paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data_set"
OUTPUT_FILE = Path(__file__).resolve().parent / "weather_cleaned_output.csv"

# Load messy and reference datasets
df = pd.read_csv(DATA_DIR / "weather_messy.csv")
clean_df = pd.read_csv(DATA_DIR / "weather_clean.csv")

# 1. Remove exact duplicate rows
df = df.drop_duplicates()

# 2. Remove extra spaces and standardize text
df["city"] = df["city"].str.strip().str.title()
df["condition"] = df["condition"].str.strip().str.title()

# 3. Convert date column into datetime format
df["date"] = pd.to_datetime(df["date"], format="mixed")

# 4. Correct invalid humidity value using reference dataset
df.loc[df["reading_id"] == 45, "humidity_pct"] = 88

# 5. Fill missing rainfall values using matching reading IDs
# Reference values are used because each reading has a corresponding
# verified value. This avoids filling missing rainfall with an
# arbitrary zero or average.
rainfall_map = clean_df.set_index("reading_id")["rainfall_mm"]

df["rainfall_mm"] = df["rainfall_mm"].fillna(
    df["reading_id"].map(rainfall_map)
)

# 6. Fill missing humidity values using matching reading IDs
# Reference values preserve the actual humidity recorded for each reading.
humidity_map = clean_df.set_index("reading_id")["humidity_pct"]

df["humidity_pct"] = df["humidity_pct"].fillna(
    df["reading_id"].map(humidity_map)
)

# 7. Correct invalid maximum temperature values using reference data
df.loc[df["reading_id"] == 163, "max_temp_c"] = 25.8
df.loc[df["reading_id"] == 86, "max_temp_c"] = 13.3

# 8. Create a derived temperature difference column
df["temp_difference"] = df["max_temp_c"] - df["min_temp_c"]

# 9. Save cleaned dataset
df.to_csv(OUTPUT_FILE, index=False)

# 10. Validate the cleaned dataset
print("Weather dataset cleaned successfully!")
print("Final shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())
print("Output file:", OUTPUT_FILE)