# Movie Recommendation System

movies = {
    "Avengers": ["action", "superhero", "sci-fi"],
    "Iron Man": ["action", "superhero", "sci-fi"],
    "Thor": ["action", "superhero", "fantasy"],
    "Harry Potter": ["fantasy", "magic", "adventure"],
    "Spider-Man": ["action", "superhero", "adventure"],
    "The Hobbit": ["fantasy", "adventure"],
    "Interstellar": ["sci-fi", "space", "drama"],
    "Inception": ["sci-fi", "action", "thriller"],
    "Titanic": ["romance", "drama"],
    "The Notebook": ["romance", "drama"]
}


def recommend(movie):
    if movie not in movies:
        print("Sorry, movie not found.")
        return

    selected_genres = set(movies[movie])
    recommendations = []

    for other_movie in movies:
        if other_movie == movie:
            continue

        other_genres = set(movies[other_movie])

        common = selected_genres.intersection(other_genres)

        recommendations.append((len(common), other_movie))

    recommendations.sort(reverse=True)

    print("\nRecommended movies:")

    for score, name in recommendations[:3]:
        print(name)


print("===== MOVIE RECOMMENDATION SYSTEM =====")

print("\nAvailable movies:")
for movie in movies:
    print("-", movie)

user_movie = input("\nEnter a movie you like: ")

recommend(user_movie)