import pandas as pd

file_path = "data/cleaned_netflix.csv"

df = pd.read_csv(file_path)

incorrect_rating_mask = df["rating"].str.fullmatch(
    r"\s*\d+\s*min\s*",
    case=False,
    na=False
)

df.loc[incorrect_rating_mask, "duration"] = df.loc[
    incorrect_rating_mask, "rating"
]

df.loc[incorrect_rating_mask, "rating"] = "Not Available"

df.to_csv(file_path, index=False)

print("Corrected records:")
print(
    df.loc[
        df["title"].str.contains("Louis C.K.", case=False, na=False),
        ["title", "rating", "duration"]
    ]
)

print("\nTotal missing values:", df.isnull().sum().sum())
print("Corrected dataset saved successfully.")
