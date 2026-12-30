import pandas as pd
import numpy as np

from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
# Dataset path
file_path = "data/ml-100k/ml-100k/u.item"

# Genre names
genre_columns = [
    "unknown", "Action", "Adventure", "Animation",
    "Children", "Comedy", "Crime", "Documentary",
    "Drama", "Fantasy", "Film-Noir", "Horror",
    "Musical", "Mystery", "Romance", "Sci-Fi",
    "Thriller", "War", "Western"
]

# Column names
columns = [
    "movie_id", "title", "release_date",
    "video_release_date", "imdb_url"
] + genre_columns

# Load data
movies = pd.read_csv(
    file_path,
    sep="|",
    encoding="latin-1",
    header=None,
    names=columns
)
# Handle missing movie titles
movies["title"] = movies["title"].fillna("").astype(str)
# Convert movie titles into TF-IDF vectors
tfidf = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2)
)

title_vectors = tfidf.fit_transform(movies["title"])

print("\nTF-IDF Matrix Shape:")
print(title_vectors.shape)
# Calculate similarity between movie titles
title_similarity_matrix = cosine_similarity(title_vectors)

print("\nTitle Similarity Matrix Shape:")
print(title_similarity_matrix.shape)
print(movies.head())

print("\nDataset Shape:")
print(movies.shape)

# Extract movie genre features
genre_features = movies[genre_columns]

# Display the first 5 encoded movies
print("\nGenre Vectors:")
print(genre_features.head())

# Check the shape
print("\nGenre Matrix Shape:")
print(genre_features.shape)

from sklearn.metrics.pairwise import cosine_similarity

# Calculate similarity between all movies
similarity_matrix = cosine_similarity(genre_features)
# Combine genre and title similarity

combined_similarity_matrix = (
    0.8 * similarity_matrix +
    0.2 * title_similarity_matrix
)
print("\nCombined Similarity Matrix Shape:")
print(combined_similarity_matrix.shape)
# Display matrix shape
print("\nSimilarity Matrix Shape:")
print(similarity_matrix.shape)

# Display similarity between first 5 movies
print("\nSimilarity Matrix:")
print(similarity_matrix[:5, :5])

def recommend_movies(movie_title, top_n=10):

    # Find movie index
    movie_indices = movies[
        movies["title"].str.contains(
            movie_title, case=False, na=False, regex=False
        )
    ]

    if movie_indices.empty:
        print("Movie not found!")
        return

    # Get the first matching movie
    movie_index = movie_indices.index[0]

    # Get similarity scores
    similarity_scores = list(
        enumerate(similarity_matrix[movie_index])
    )

    # Sort by similarity (highest first)
    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    # Exclude the selected movie itself
    similarity_scores = similarity_scores[1:top_n + 1]

    # Display recommendations
    print(f"\nMovies similar to {movies.iloc[movie_index]['title']}:\n")

    for index, score in similarity_scores:
        print(
            f"{movies.iloc[index]['title']} "
            f"- Similarity: {score:.2f}"
        )

# Check diagonal values
print("\nDiagonal Check:")
print(np.diag(similarity_matrix)[:5])

# Check symmetry
print("\nSymmetry Check:")
print(np.allclose(
    similarity_matrix,
    similarity_matrix.T
))

# Check score range
print("\nSimilarity Range:")
print(similarity_matrix.min(),
      similarity_matrix.max())

print("\n--- TEST 1 ---")
recommend_movies("Toy Story")

print("\n--- TEST 2 ---")
recommend_movies("GoldenEye")

print("\n--- TEST 3 ---")
recommend_movies("Get Shorty")

print("\n--- TEST 4 ---")
recommend_movies("Nonexistent Movie")

def recommend_improved(movie_title, top_n=10):

    # Find movie index
    movie_indices = movies[
        movies["title"].str.contains(
            movie_title, case=False, na=False, regex=False
        )
    ]

    if movie_indices.empty:
        print("Movie not found!")
        return

    movie_index = movie_indices.index[0]

    # Get combined similarity scores
    similarity_scores = list(
        enumerate(combined_similarity_matrix[movie_index])
    )

    # Sort by similarity
    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    # Exclude selected movie
    similarity_scores = similarity_scores[1:top_n + 1]

    print(f"\nImproved recommendations for {movies.iloc[movie_index]['title']}:\n")

    for index, score in similarity_scores:
        print(
            f"{movies.iloc[index]['title']} "
            f"- Similarity: {score:.2f}"
        )

print("\n--- IMPROVED RECOMMENDER TEST ---")

recommend_improved("Toy Story")

recommend_improved("GoldenEye")

recommend_improved("Get Shorty")

def compare_recommendations(movie_title, top_n=5):

    print("\n========== GENRE-ONLY ==========")
    recommend_movies(movie_title, top_n)

    print("\n========== GENRE + TITLE ==========")
    recommend_improved(movie_title, top_n)

print("\n========== DAY 11 COMPARISON ==========")

compare_recommendations("Toy Story", 5)

compare_recommendations("GoldenEye", 5)

compare_recommendations("Get Shorty", 5)