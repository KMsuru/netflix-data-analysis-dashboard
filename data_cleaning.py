
import pandas as pd
import numpy as np

df = pd.read_csv("data/netflix_titles.csv")

df["director"] = df["director"].fillna("Not Available")
df["cast"] = df["cast"].fillna("Not Available")
df["country"] = df["country"].fillna("Not Available")
df["rating"] = df["rating"].fillna("Not Available")
df["duration"] = df["duration"].fillna("Not Available")

df = df.drop_duplicates()

df["date_added"] = pd.to_datetime(
    df["date_added"].str.strip(),
    errors="coerce"
)

df.to_csv("data/cleaned_netflix.csv", index=False)

print("Final dataset shape:", df.shape)
print("Total missing values:", df.isnull().sum().sum())
print("Total duplicate records:", df.duplicated().sum())
print("Cleaned dataset saved successfully.")
