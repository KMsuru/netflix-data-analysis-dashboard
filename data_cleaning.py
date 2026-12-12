
import pandas as pd
import numpy as np

df = pd.read_csv("data/netflix_titles.csv")

print(df.head())
print(df.tail())
print(df.sample(5))

print("Dataset shape:", df.shape)

print("Column names:")
print(df.columns)

print("Dataset information:")
df.info()

print("Descriptive statistics:")
print(df.describe())

print("Missing values in each column:")
print(df.isnull().sum())

missing_percentage = (df.isnull().sum() / len(df)) * 100

print("Missing value percentages:")
print(missing_percentage)

duplicate_count = df.duplicated().sum()
print("Total duplicate records:", duplicate_count)

categorical_columns = df.select_dtypes(include=["str"]).columns

print("Unique values in categorical columns:")

for column in categorical_columns:
    print(column, ":", df[column].nunique())

print("Content types:")
print(df["type"].value_counts())

print("Content ratings:")
print(df["rating"].value_counts(dropna=False))

print("Content durations:")
print(df["duration"].value_counts(dropna=False).head(20))

print("Top 20 countries:")
print(df["country"].value_counts().head(20))

print("Top 20 genres:")
print(df["listed_in"].value_counts().head(20))

df["director"] = df["director"].fillna("Not Available")

print("Missing director values:", df["director"].isnull().sum())

df["cast"] = df["cast"].fillna("Not Available")
df["country"] = df["country"].fillna("Not Available")

print("Missing cast values:", df["cast"].isnull().sum())
print("Missing country values:", df["country"].isnull().sum())

df["rating"] = df["rating"].fillna("Not Available")
df["duration"] = df["duration"].fillna("Not Available")

print("Missing rating values:", df["rating"].isnull().sum())
print("Missing duration values:", df["duration"].isnull().sum())

df = df.drop_duplicates()

print("Duplicate records after cleaning:", df.duplicated().sum())
print("Dataset shape after cleaning:", df.shape)

df["date_added"] = pd.to_datetime(df["date_added"].str.strip(), errors="coerce")

print("Date column data type:", df["date_added"].dtype)
print("Missing dates after conversion:", df["date_added"].isnull().sum())

print("Final dataset shape:", df.shape)
print("Total missing values:", df.isnull().sum().sum())
print("Total duplicate records:", df.duplicated().sum())

df.to_csv("data/cleaned_netflix.csv", index=False)

print("Cleaned dataset saved successfully.")