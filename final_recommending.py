"""
Name: Rohan Seelamsetty
PennKey: rohanks
Recitation: 207
Program Execution: run this and then use make_recommendations.py
Description: visualizes our collection of movie reviews and builds some simple tools for algorithmic recommendation.
"""


from collections import defaultdict
import json
from math import sqrt
import random


class MovieRecommender:
    def __init__(self, movie_info_filename: str, user_ratings_filename: str):
        """
        Inputs:
        movie_info_filename: name of JSON file containing mapping of movie IDs
                             to info
        user_ratings_filename: name of JSON file containing mapping of user
                               IDs to ratings
        """
        movie_info_file = open(movie_info_filename, "r")
        user_ratings_file = open(user_ratings_filename, "r")

        self.movie_info = MovieRecommender.read_from_json(movie_info_file)
        self.all_user_ratings = MovieRecommender.read_from_json(
            user_ratings_file
        )

        movie_info_file.close()
        user_ratings_file.close()

        self.all_user_preferences = {
            int(user_id): self.ratings_to_preferences(user_ratings)
            for user_id, user_ratings in self.all_user_ratings.items()
        }

    @staticmethod
    def read_from_json(file):
        """
        You don't need to do anything with this function!
        Inputs:
        file:   pointer to file containing the dictionary to process

        Returns:
        The dictionary represented by the JSON, transforming all string
        keys into int keys for consistency.
        """
        dictionary = {int(k): v for k, v in json.load(file).items()}
        for key in dictionary:
            value = dictionary[key]
            if isinstance(value, dict):
                dictionary[key] = {int(k): v for k, v in value.items()}
        return dictionary

    def add_new_ratings(self, new_ratings_filename: str):
        """
        You don't need to do anything with this function!
        Inputs:
        new_ratings_filename:   file of new ratings JSON to include.
        """
        new_ratings_file = open(new_ratings_filename, "r")
        new_ratings = MovieRecommender.read_from_json(new_ratings_file)
        new_ratings_file.close()

        new_preferences = {
            int(user_id): self.ratings_to_preferences(user_ratings)
            for user_id, user_ratings in new_ratings.items()
        }
        self.all_user_ratings.update(new_ratings)
        self.all_user_preferences.update(new_preferences)

    # TODO!
    def ratings_to_preferences(self, user_ratings: dict[int, float]) -> dict[str, float]:
        genre_total = defaultdict(float)
        genre_count = defaultdict(int)
        for movie_id in user_ratings:
            rating = user_ratings[movie_id]
            genres = self.movie_info[movie_id][1]
            for genre in genres:
                genre_count[genre] += 1
                genre_total[genre] += rating
        genre_avg = {}
        for genre in genre_total:
            genre_avg[genre] = genre_total[genre] / genre_count[genre]
        return genre_avg

    # TODO!
    @staticmethod  # I've tested this w prints = know it works
    def cosine_similarity(first: dict[str, float], second: dict[str, float]) -> float:
        """Calculates the cosine similarity between the two users' ratings profiles.

        Args:
            first (dict[str, float]): first user's ratings profile
            second (dict[str, float]): second user's ratings profile

        Returns:
            float: cosine similarity of the two users' ratings profiles.
        """
        common_genres = set(first.keys() & second.keys())
        numerator = 0
        for genre in common_genres:
            numerator += first[genre] * second[genre]
        # denominator setup
        sum_first_sq = 0
        for genre in first:
            sum_first_sq += first[genre] ** 2
        sum_second_sq = 0
        for genre in second:
            sum_second_sq += second[genre] ** 2
        denominator = sqrt(sum_first_sq) * sqrt(sum_second_sq)
        if denominator == 0:
            return 0

        return numerator / denominator

    # TODO!

    def find_similar_user_by_id(self, user_id: int) -> int:
        """Find the ID of a user who has the preferences
        that are most similar to the user whose ID was
        passed in as input.

        Args:
            user_id (int): ID of the user to find another similar user to

        Returns:
            int: id of the user with preferences most similar to the input
                 user; ties broken in favor of higher ID values.
        """
        my_pref = self.all_user_preferences[user_id]
        best_similarity = -1
        best_user_id = -1
        for other_id, other_pref in self.all_user_preferences.items():
            if other_id != user_id:
                similarity = MovieRecommender.cosine_similarity(
                    my_pref, other_pref)
                if similarity > best_similarity or (similarity == best_similarity and other_id > best_user_id):
                    best_similarity = similarity
                    best_user_id = other_id
        return best_user_id

    # TODO!
    def make_recommendations_for_id(self, recommender_id: int, recipient_id: int) -> set[str]:
        recipient_pref = self.all_user_preferences[recipient_id]
        # Finding top 2 preferences
        top_genre = ""
        second_genre = ""
        top_rating = -1
        second_rating = -1

        for genre, rating in recipient_pref.items():
            if rating > top_rating:
                second_rating = top_rating
                top_rating = rating
                second_genre = top_genre
                top_genre = genre
            elif rating > second_rating:
                second_rating = rating
                second_genre = genre
        top_genres = {top_genre, second_genre}

        # Finding the possible movies
        recommender_ratings = self.all_user_ratings[recommender_id]
        recipient_rated_movies = self.all_user_ratings[recipient_id]

        possible = []
        for movie_id, rating in recommender_ratings.items():
            if movie_id not in recipient_rated_movies:
                movie_genres = self.movie_info[movie_id][1]
                match = False
                for genre in movie_genres:
                    if genre in top_genres:
                        match = True
                if match:
                    movie_name = self.movie_info[movie_id][0]
                    possible.append((rating, movie_name))
        # Picking the 5 films
        possible.sort(reverse = True)
        reccs = {movie for rating, movie in possible[:5]}

        return reccs
