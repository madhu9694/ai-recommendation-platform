
import pandas as pd
import numpy as np
import os

# Create output directory
os.makedirs("processed_data", exist_ok=True)
# Dataset paths
DATA_PATH = "data/ml-100k/ml-100k"

# Load ratings
ratings = pd.read_csv(
    f"{DATA_PATH}/u.data",
    sep="\t",
    names=["user_id", "movie_id", "rating", "timestamp"]
)

# Load movie information
movies = pd.read_csv(
    f"{DATA_PATH}/u.item",
    sep="|",
    encoding="latin-1",
    header=None,
    usecols=[0, 1],
    names=["movie_id", "title"]
)

print("Ratings Dataset:")
print(ratings.head())

print("\nMovies Dataset:")
print(movies.head())

print("\nRatings Shape:", ratings.shape)
print("Movies Shape:", movies.shape)

# Check missing values
print("\nMissing Values in Ratings:")
print(ratings.isnull().sum())

print("\nMissing Values in Movies:")
print(movies.isnull().sum())

# Remove rows with missing essential information
ratings = ratings.dropna(
    subset=["user_id", "movie_id", "rating"]
)

movies = movies.dropna(
    subset=["movie_id", "title"]
)

print("\nAfter handling missing values:")
print("Ratings:", ratings.shape)
print("Movies:", movies.shape)


# Check duplicate records
print(
    "Duplicate rating rows:",
    ratings.duplicated().sum()
)

# Check duplicate user-movie combinations
print(
    "Duplicate user-movie pairs:",
    ratings.duplicated(
        subset=["user_id", "movie_id"]
    ).sum()
)

# Remove exact duplicate records
ratings = ratings.drop_duplicates()

# Keep one rating per user-movie pair
ratings = ratings.drop_duplicates(
    subset=["user_id", "movie_id"],
    keep="last"
)

# Remove duplicate movie records
movies = movies.drop_duplicates(
    subset=["movie_id"],
    keep="first"
)

print("\nAfter removing duplicates:")
print("Ratings:", ratings.shape)
print("Movies:", movies.shape)


# Create user-item matrix
user_item_matrix = ratings.pivot(
    index="user_id",
    columns="movie_id",
    values="rating"
)

print("\nUser-Item Matrix:")
print(user_item_matrix.head())

print("\nMatrix Shape:")
print(user_item_matrix.shape)

print("\nMissing Entries:")
print(user_item_matrix.isnull().sum().sum())


# Rating distribution
rating_counts = ratings["rating"].value_counts().sort_index()

print("\nRating Distribution:")
print(rating_counts)

# Average rating
print(
    "\nAverage Rating:",
    ratings["rating"].mean()
)

# Minimum and maximum rating
print("Minimum Rating:", ratings["rating"].min())
print("Maximum Rating:", ratings["rating"].max())

# Plot rating distribution
import matplotlib.pyplot as plt

rating_counts.plot(
    kind="bar",
    title="Movie Rating Distribution",
    xlabel="Rating",
    ylabel="Number of Ratings"
)

plt.tight_layout()
plt.savefig("processed_data/rating_distribution.png")
plt.show()


# Merge ratings with movie information
clean_data = ratings.merge(
    movies,
    on="movie_id",
    how="inner"
)

print("\nCombined Dataset:")
print(clean_data.head())

print("\nCombined Shape:")
print(clean_data.shape)



# Save cleaned ratings
clean_data.to_csv(
    "processed_data/clean_ratings.csv",
    index=False
)

# Save cleaned movies
movies.to_csv(
    "processed_data/clean_movies.csv",
    index=False
)

# Save user-item matrix
user_item_matrix.to_csv(
    "processed_data/user_item_matrix.csv"
)

print("\nAll processed datasets saved successfully!")