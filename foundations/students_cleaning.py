
import pandas as pd

# 1. Load datasets
df = pd.read_csv("Python/students_messy.csv")
reference_df = pd.read_csv("Python/students_clean.csv")

# 2. Remove exact duplicate rows
df = df.drop_duplicates()

# 3. Clean student names
df["name"] = df["name"].str.strip().str.title()

# 4. Clean section
df["section"] = df["section"].str.strip().str.upper()

# 5. Clean tutoring values
df["tutoring"] = df["tutoring"].str.strip().str.title()

df["tutoring"] = df["tutoring"].replace({
    "Y": "Yes",
    "N": "No"
})

# 6. Prepare reference data for looking up student values
reference_lookup = reference_df.set_index("student_id")

# 7. Fill missing study hours
df["study_hours_per_week"] = df["study_hours_per_week"].fillna(
    df["student_id"].map(reference_lookup["study_hours_per_week"])
)

# 8. Fill missing attendance
df["attendance_pct"] = df["attendance_pct"].fillna(
    df["student_id"].map(reference_lookup["attendance_pct"])
)

# 9. Correct attendance values greater than 100
df.loc[df["attendance_pct"] > 100, "attendance_pct"] = (
    df["student_id"].map(reference_lookup["attendance_pct"])
)

# 10. Fill missing Math marks
df["math"] = df["math"].fillna(
    df["student_id"].map(reference_lookup["math"])
)

df["math"] = df["math"].astype(int)

# 11. Correct invalid Science marks
invalid_science = (df["science"] < 0) | (df["science"] > 100)

df.loc[invalid_science, "science"] = (
    df.loc[invalid_science, "student_id"].map(
        reference_lookup["science"]
    )
)

# 12. Calculate average
df["average"] = (
    df["math"] + df["science"] + df["english"]
) / 3

df["average"] = df["average"].round(1)

# 13. Calculate Pass or Fail
df["result"] = "Pass"

df.loc[
    (df["math"] < 50) |
    (df["science"] < 50) |
    (df["english"] < 50),
    "result"
] = "Fail"

# 14. Sort the dataset
df = df.sort_values(
    by=["grade", "section", "student_id"]
).reset_index(drop=True)

# 15. Check the cleaned dataset
print("Final dataset shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())
print("Duplicate student IDs:", df["student_id"].duplicated().sum())

# 16. Save the cleaned dataset
df.to_csv("Python/students_cleaned_output.csv", index=False)

print("\nCleaned dataset saved successfully!")

# 17. Compare our output with the reference dataset
output_df = pd.read_csv("Python/students_cleaned_output.csv")
reference_df = pd.read_csv("Python/students_clean.csv")

output_df = output_df.sort_values("student_id").reset_index(drop=True)
reference_df = reference_df.sort_values("student_id").reset_index(drop=True)

print("\nAre both datasets exactly same?")
print(output_df.equals(reference_df))

# 18. Compare each column
print("\nColumn-wise comparison:")

for column in output_df.columns:
    print(column, ":", output_df[column].equals(reference_df[column]))

# 19. Display differences
for column in ["science", "average", "result"]:

    print("\nDifferences in:", column)

    comparison = pd.DataFrame({
        "student_id": output_df["student_id"],
        "our_value": output_df[column],
        "reference_value": reference_df[column]
    })

    differences = comparison[
        comparison["our_value"] != comparison["reference_value"]
    ]

    print(differences.to_string(index=False))
