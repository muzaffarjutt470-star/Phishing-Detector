import pandas as pd

input_file = "data/realistic/url_features_extracted1.csv"
output_file = "data/realistic/url_features_clean.csv"

df = pd.read_csv(input_file)

print("Original rows:", len(df))

# Remove rows without a class label
df = df.dropna(subset=["ClassLabel"])

# Remove duplicate rows
df = df.drop_duplicates()

# Convert labels to integers
df["ClassLabel"] = df["ClassLabel"].astype(int)

# Save cleaned dataset
df.to_csv(output_file, index=False)

print("Clean dataset saved!")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("\nClasses:")
print(df["ClassLabel"].value_counts())
