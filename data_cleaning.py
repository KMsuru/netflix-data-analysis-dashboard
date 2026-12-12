import pandas as pd
import numpy as np

df = pd.read_csv("data/netflix_titles.csv")

categorical_columns = df.select_dtypes(include=["str"]).columns




for column in categorical_columns:
    print(column, ":", df[column].nunique())

# Inspect genre values
print("Top 20 genres:")
print(df["listed_in"].value_counts().head(20))