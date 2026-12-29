import pandas as pd
import numpy as np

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