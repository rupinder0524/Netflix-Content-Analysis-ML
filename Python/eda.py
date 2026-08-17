import pandas as pd

# Load dataset
df = pd.read_csv("Dataset/netflix_titles.csv")

# Basic information
print("Dataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())


import matplotlib.pyplot as plt
import seaborn as sns

# Movies vs TV Shows
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="type")

plt.title("Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")

plt.savefig("Images/ content_type.png")
plt.show()


# Conent By Raing
plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    y="rating",
    order=df["rating"].value_counts().index
)

plt.title("Netflix Content by Rating")
plt.xlabel("Number of Titles")
plt.ylabel("Rating")
plt.savefig("Images/ rating_analysis.png")
plt.show()

# Content Released By Year

year_counts = df["release_year"].value_counts().sort_index()

plt.figure(figsize=(12, 5))

plt.plot(year_counts.index, year_counts.values)

plt.title("Netflix Content by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.savefig("Images/ Release_year.png")
plt.show()

# Top 10 Countries
country_data = df["country"].dropna().str.split(", ").explode()

top_countries = country_data.value_counts().head(10)

plt.figure(figsize=(10, 5))

sns.barplot(
    x=top_countries.values,
    y=top_countries.index
)

plt.title("Top 10 Countries by Netflix Content")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.savefig("Images/ top_countries.png")
plt.show()


# Genre Analysis

genre_data = df["listed_in"].dropna().str.split(", ").explode()

top_genres = genre_data.value_counts().head(10)

print("\nTop 10 Genres:")
print(top_genres)

# Plot
plt.figure(figsize=(10, 5))

sns.barplot(
    x=top_genres.values,
    y=top_genres.index
)

plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")
plt.savefig("Images/ top_genres.png")
plt.show()