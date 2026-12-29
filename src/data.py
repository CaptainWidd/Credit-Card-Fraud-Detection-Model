import glob
import pandas as pd

matches = glob.glob("**/creditcard.csv", recursive=True)
csv_path = matches[0] if matches else "creditcard.csv"
df = pd.read_csv(csv_path)

assert len(df) > 280_000, f"Unexpected row count: {len(df)}"
assert {"Time", "Class"}.issubset(df.columns), "Missing Time or Class column"
assert df.isna().sum().sum() == 0, "Unexpected missing values"

print("Data check passed | Shape:", df.shape, "| Class counts:", df["Class"].value_counts().to_dict())
