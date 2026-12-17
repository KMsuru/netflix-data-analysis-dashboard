
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ============================================================
# 1. LOAD DATASET AND HANDLE DATA QUALITY ISSUES
# ============================================================

df = pd.read_csv(
    "data/cleaned_netflix.csv",
    parse_dates=["date_added"]
)

# Correct duration values mistakenly stored in the rating column

incorrect_rating_mask = df["rating"].str.fullmatch(
    r"\s*\d+\s*min\s*",
    case=False,
    na=False
)

missing_duration_mask = (
    incorrect_rating_mask &
    (df["duration"] == "Not Available")
)

df.loc[missing_duration_mask, "duration"] = df.loc[
    missing_duration_mask, "rating"
]

df.loc[incorrect_rating_mask, "rating"] = "Not Available"

# Create year_added from date_added

df["year_added"] = df["date_added"].dt.year

# Display data quality summary

print("\nDATA QUALITY SUMMARY")
print("Total Records:", len(df))
print("Missing Dates:", df["date_added"].isna().sum())
print("Duplicate Records:", df.duplicated().sum())


# ============================================================
# 2. CONTENT DISTRIBUTION
# ============================================================

content_counts = df["type"].value_counts()

content_percentages = (
    df["type"].value_counts(normalize=True) * 100
)

movie_percentage = content_percentages["Movie"]
tv_show_percentage = content_percentages["TV Show"]

plt.figure(figsize=(8, 8))

plt.pie(
    content_counts,
    labels=content_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Netflix Movies vs TV Shows Distribution")
plt.show()


# ============================================================
# 3. NETFLIX CONTENT ADDED BY YEAR
# ============================================================

yearly_content = (
    df["year_added"]
    .value_counts()
    .sort_index()
)

plt.figure(figsize=(12, 6))

sns.lineplot(
    x=yearly_content.index,
    y=yearly_content.values,
    marker="o"
)

plt.title("Netflix Content Added by Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# ============================================================
# 4. MOVIES VS TV SHOWS ADDED BY YEAR
# ============================================================

yearly_type_wide = (
    df.dropna(subset=["year_added"])
    .groupby(["year_added", "type"])
    .size()
    .unstack(fill_value=0)
    .reindex(columns=["Movie", "TV Show"], fill_value=0)
)

full_year_range = range(
    int(df["year_added"].min()),
    int(df["year_added"].max()) + 1
)

yearly_type_wide = yearly_type_wide.reindex(
    full_year_range,
    fill_value=0
)

yearly_type = (
    yearly_type_wide
    .rename_axis("year_added")
    .reset_index()
    .melt(
        id_vars="year_added",
        var_name="type",
        value_name="count"
    )
)

# Calculate average yearly additions, including zero-count years

average_additions_by_type = (
    yearly_type.groupby("type")["count"].mean()
)

print("\nAVERAGE YEARLY ADDITIONS BY CONTENT TYPE")
print(average_additions_by_type.round(2))

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=yearly_type,
    x="year_added",
    y="count",
    hue="type",
    marker="o"
)

plt.title("Movies vs TV Shows Added by Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.show()


# ============================================================
# 5. ORIGINAL RELEASE YEAR ANALYSIS
# ============================================================

release_year_counts = (
    df["release_year"]
    .value_counts()
    .sort_index()
)

most_common_release_year = release_year_counts.idxmax()

print("\nMOST COMMON ORIGINAL RELEASE YEAR:", most_common_release_year)
print("NUMBER OF TITLES:", release_year_counts.max())

plt.figure(figsize=(12, 6))

sns.lineplot(
    x=release_year_counts.index,
    y=release_year_counts.values,
    marker="o"
)

plt.title("Netflix Content by Original Release Year")
plt.xlabel("Original Release Year")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.show()


# ============================================================
# 6. MOVIES VS TV SHOWS BY ORIGINAL RELEASE YEAR
# ============================================================

release_year_type = (
    df.groupby(["release_year", "type"])
    .size()
    .reset_index(name="count")
)

plt.figure(figsize=(14, 6))

sns.lineplot(
    data=release_year_type,
    x="release_year",
    y="count",
    hue="type"
)

plt.title("Movies vs TV Shows by Original Release Year")
plt.xlabel("Original Release Year")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.show()


# ============================================================
# 7. COUNTRY ANALYSIS
# ============================================================

country_data = (
    df.loc[
        df["country"] != "Not Available",
        ["country", "type"]
    ]
    .copy()
)

country_data["country"] = (
    country_data["country"].str.split(", ")
)

country_data = country_data.explode("country")

# Find top 10 countries

country_counts = (
    country_data["country"]
    .value_counts()
    .head(10)
)

top_countries = country_counts.index

# Compare Movies and TV Shows by country

country_type_top10 = (
    country_data[
        country_data["country"].isin(top_countries)
    ]
    .groupby(["country", "type"])
    .size()
    .reset_index(name="count")
)

# Overall country chart

plt.figure(figsize=(12, 6))

sns.barplot(
    x=country_counts.values,
    y=country_counts.index
)

plt.title("Top 10 Countries by Netflix Content")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()
plt.show()

# Country-wise Movies vs TV Shows comparison

plt.figure(figsize=(14, 7))

sns.barplot(
    data=country_type_top10,
    x="country",
    y="count",
    hue="type"
)

plt.title("Movies vs TV Shows by Top 10 Countries")
plt.xlabel("Country")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# ============================================================
# 8. GENRE ANALYSIS
# ============================================================

genre_data = (
    df[["listed_in", "type"]]
    .assign(
        listed_in=lambda x: x["listed_in"].str.split(", ")
    )
    .explode("listed_in")
)

# Overall genre counts

genre_counts = (
    genre_data["listed_in"]
    .value_counts()
    .head(10)
)

total_genres = genre_data["listed_in"].nunique()

# Compare genres by content type

genre_type_counts = (
    genre_data.groupby(["listed_in", "type"])
    .size()
    .reset_index(name="count")
)

top_genres = genre_counts.index

genre_type_top10 = genre_type_counts[
    genre_type_counts["listed_in"].isin(top_genres)
]

# Overall genre chart

plt.figure(figsize=(12, 6))

sns.barplot(
    x=genre_counts.values,
    y=genre_counts.index
)

plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")
plt.tight_layout()
plt.show()

# Genre-wise Movies vs TV Shows comparison

plt.figure(figsize=(14, 7))

sns.barplot(
    data=genre_type_top10,
    x="listed_in",
    y="count",
    hue="type"
)

plt.title("Movies vs TV Shows by Top 10 Genres")
plt.xlabel("Genre")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# ============================================================
# 9. CONTENT RATINGS ANALYSIS
# ============================================================

# Exclude unavailable ratings from actual rating categories

valid_ratings = df.loc[
    df["rating"] != "Not Available",
    "rating"
]

rating_counts = (
    valid_ratings
    .value_counts()
    .head(10)
)

total_ratings = valid_ratings.nunique()

# Compare ratings by content type

rating_type_counts = (
    df.loc[df["rating"] != "Not Available"]
    .groupby(["rating", "type"])
    .size()
    .reset_index(name="count")
)

top_ratings = rating_counts.index

rating_type_top10 = rating_type_counts[
    rating_type_counts["rating"].isin(top_ratings)
]

# Overall rating chart

plt.figure(figsize=(12, 6))

sns.barplot(
    x=rating_counts.values,
    y=rating_counts.index
)

plt.title("Top 10 Netflix Content Ratings")
plt.xlabel("Number of Titles")
plt.ylabel("Rating")
plt.tight_layout()
plt.show()

# Rating-wise Movies vs TV Shows comparison

plt.figure(figsize=(12, 7))

sns.barplot(
    data=rating_type_top10,
    x="rating",
    y="count",
    hue="type"
)

plt.title("Movies vs TV Shows by Content Rating")
plt.xlabel("Content Rating")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.show()


# ============================================================
# 10. MOVIE DURATION ANALYSIS
# ============================================================

movie_duration = (
    df.loc[df["type"] == "Movie", "duration"]
    .str.extract(r"(\d+)")[0]
    .astype(float)
)

average_movie_duration = movie_duration.mean()

plt.figure(figsize=(12, 6))

sns.histplot(
    movie_duration.dropna(),
    bins=30,
    kde=True
)

plt.title("Distribution of Netflix Movie Durations")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Number of Movies")
plt.tight_layout()
plt.show()


# ============================================================
# 11. TV SHOW SEASONS ANALYSIS
# ============================================================

tv_seasons = (
    df.loc[df["type"] == "TV Show", "duration"]
    .str.extract(r"(\d+)")[0]
    .astype(float)
)

average_tv_seasons = tv_seasons.mean()

plt.figure(figsize=(10, 6))

sns.countplot(
    x=tv_seasons.dropna().astype(int)
)

plt.title("Distribution of Netflix TV Show Seasons")
plt.xlabel("Number of Seasons")
plt.ylabel("Number of TV Shows")
plt.tight_layout()
plt.show()


# ============================================================
# 12. KPI CALCULATIONS
# ============================================================

total_titles = len(df)

total_movies = (df["type"] == "Movie").sum()

total_tv_shows = (df["type"] == "TV Show").sum()

total_countries = country_data["country"].nunique()

average_movie_release_year = (
    df.loc[df["type"] == "Movie", "release_year"].mean()
)

average_tv_release_year = (
    df.loc[df["type"] == "TV Show", "release_year"].mean()
)

average_releases_per_year = yearly_content.mean()

# Display KPIs

print("\n" + "=" * 45)
print("KEY PERFORMANCE INDICATORS")
print("=" * 45)

print("Total Netflix Titles:", total_titles)
print("Total Movies:", total_movies)
print("Total TV Shows:", total_tv_shows)
print("Total Countries:", total_countries)
print("Total Genres:", total_genres)
print("Total Valid Rating Categories:", total_ratings)

print("Movie Percentage:", round(movie_percentage, 2), "%")
print("TV Show Percentage:", round(tv_show_percentage, 2), "%")

print(
    "Average Movie Duration:",
    round(average_movie_duration, 2),
    "minutes"
)

print(
    "Average TV Show Seasons:",
    round(average_tv_seasons, 2)
)

print(
    "Average Movie Release Year:",
    round(average_movie_release_year, 2)
)

print(
    "Average TV Show Release Year:",
    round(average_tv_release_year, 2)
)

print(
    "Average Releases Per Year:",
    round(average_releases_per_year, 2)
)


# ============================================================
# 13. KEY BUSINESS OBSERVATIONS
# ============================================================

most_added_year = int(yearly_content.idxmax())

most_common_genre = genre_counts.idxmax()

most_common_rating = valid_ratings.value_counts().idxmax()

print("\n" + "=" * 45)
print("KEY BUSINESS OBSERVATIONS")
print("=" * 45)

print(
    "1. Movies make up approximately",
    round(movie_percentage, 2),
    "% of Netflix content."
)

print(
    "2. The year with the most Netflix additions was",
    most_added_year
)

print(
    "3. The most common original release year was",
    most_common_release_year
)

print(
    "4. The most common genre was",
    most_common_genre
)

print(
    "5. The most common content rating was",
    most_common_rating
)
