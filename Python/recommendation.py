import pandas as pd

# Load dataset
df = pd.read_csv("Dataset/netflix_titles.csv")

# Fill missing values
columns = ["director", "cast", "country", "listed_in", "description"]

for column in columns:
    df[column] = df[column].fillna("")

# Combine important information
df["combined_features"] = (
    df["type"] + " " +
    df["director"] + " " +
    df["cast"] + " " +
    df["country"] + " " +
    df["listed_in"] + " " +
    df["description"]
)

# Display the result
print(df[["title", "combined_features"]].head())


from sklearn.feature_extraction.text import TfidfVectorizer

# Create TF-IDF Vectorizer
tfidf = TfidfVectorizer(stop_words="english")

# Convert combined features into numerical vectors
tfidf_matrix = tfidf.fit_transform(df["combined_features"])

print("\nTF-IDF Matrix Shape:")
print(tfidf_matrix.shape)

from sklearn.metrics.pairwise import cosine_similarity

# Calculate similarity between Netflix titles
similarity_matrix = cosine_similarity(tfidf_matrix)

print("\nSimilarity Matrix Shape:")
print(similarity_matrix.shape)


# Create a Recommendation Function

def recommend(title, number=5):
    # Find the title
    title_index = df[df["title"].str.lower() == title.lower()].index

    if len(title_index) == 0:
        print("Title not found.")
        return

    index = title_index[0]

    # Get similarity scores
    similarity_scores = list(enumerate(similarity_matrix[index]))

    # Sort by similarity
    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    # Get top recommendations
    recommendations = similarity_scores[1:number + 1]

    print(f"\nRecommendations for: {title}")
    print("--------------------------------")

    for i, score in recommendations:
        print(df.iloc[i]["title"])


# Ask the user for a Netflix title
user_title = input("\nEnter a Netflix title: ")

# Give recommendations
recommend(user_title, 5)

