import pandas as pd

# Load the original dataset
df = pd.read_csv("data/developer_activity.csv")

print("Original dataset shape:", df.shape)

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate records:", df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Convert timestamps into datetime format
df["start_time"] = pd.to_datetime(df["start_time"])
df["end_time"] = pd.to_datetime(df["end_time"])

# Check for invalid durations
df = df[df["duration_minutes"] > 0]

# Save cleaned dataset
df.to_csv("data/cleaned_developer_activity.csv", index=False)

print("\nData cleaning completed!")
print("Cleaned dataset shape:", df.shape)
print("Cleaned dataset saved successfully!")