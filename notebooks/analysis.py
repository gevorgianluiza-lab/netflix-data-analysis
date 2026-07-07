import pandas as pd

df = pd.read_csv("data/netflix_titles.csv")

print(df.head())
print("\nDataset shape:")
print(df.shape)
print("\nColumns:")
print(df.columns)
print("\nData types:")
print(df.dtypes)
print("\nMissing values:")
print(df.isnull().sum())

print("\nMovies and TV Shows:")
print(df["type"].value_counts())
print("\nRatings:")
print(df["rating"].value_counts())
print("\nTop 10 Countries:")
print(df["country"].value_counts().head(10))
print("\nContent Added by Year:")
print(df["release_year"].value_counts().head(10))
print("\nTop Genres:")
print(df["listed_in"].value_counts().head(10))

import matplotlib.pyplot as plt

content = df["type"].value_counts()

content.plot(kind="bar")

plt.title("Movies vs TV Shows")
plt.xlabel("Type")
plt.ylabel("Count")

plt.tight_layout()
plt.savefig("images/movies_vs_tvshows.png")
plt.show()
countries = df["country"].value_counts().head(10)

countries.plot(kind="bar", figsize=(10,5))

plt.title("Top 10 Countries")
plt.xlabel("Country")
plt.ylabel("Number of Titles")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("images/top10_countries.png")
plt.show()
ratings = df["rating"].value_counts()

ratings.plot(kind="bar", figsize=(8,5))

plt.title("Ratings Distribution")
plt.xlabel("Rating")
plt.ylabel("Count")

plt.tight_layout()

plt.savefig("images/ratings_distribution.png")
plt.show()