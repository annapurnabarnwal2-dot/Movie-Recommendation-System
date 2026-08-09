import pandas as pd

# Load CSV file
df = pd.read_csv("movies.csv")

# Take user input
movie_name = input("Enter movie name: ")

# Search movie
movie = df[df["Movie"].str.lower() == movie_name.lower()]

if movie.empty:
    print("Movie not found!")
else:
    genre = movie.iloc[0]["Genre"]

    recommendations = df[
        (df["Genre"] == genre) &
        (df["Movie"].str.lower() != movie_name.lower())
    ]

    print("\nRecommended Movies:")
    print(recommendations["Movie"].to_string(index=False))