
"""
Name: Rohan S
PennKey: rohanks
Recitation: 207
Description:
Scraping reviews of movies from a set of pages on the internet
"""
import requests  # as re
from bs4 import BeautifulSoup


def scrape_movie_info(slug: str) -> dict[int, tuple[str, tuple[str]]]:
    result = {}
    current_page = "page_1.html"
    while current_page != "":
        url = slug + current_page
        r = requests.get(url)
        soup = BeautifulSoup(r.text, 'html.parser')
        # get rows
        rows = soup.find_all("tr")[1:]
        for row in rows:
            data = row.find_all("td")
            # Find movie_ids
            movie_ids = int(data[0].text.strip())
            # Title
            title = data[1].text.strip()
            actual_title = title[:-7]
            # Find genres
            genres_str = data[3].text.strip()
            genres = tuple(g.strip() for g in genres_str.split(","))
            result[movie_ids] = (actual_title, genres)
        next_link = soup.find("button", attrs={"aria-label": "Next page"})
        if next_link:
            link_tag = next_link.find("a")
            if link_tag:
                current_page = link_tag["href"]
            else:
                current_page = ""
        else:
            current_page = ""
    return result


def scrape_ratings(slug: str, movie_ids: set[int]) -> dict[int, dict[int, float]]:
    result = {}
    for movie_id in movie_ids:
        url = slug + "ratings_" + str(movie_id) + ".html"
        r = requests.get(url)
        soup = BeautifulSoup(r.text, "html.parser")
        table = soup.find("table")
        # Getting the table rows
        rows = table.find_all("tr")[1:]
        ratings = {}
        user_id = 0
        for row in rows:
            data = row.find_all("td")
            user_id = int(data[0].text.strip())
            rating = float(data[1].text.strip())
            per_user = result.setdefault(user_id, {})
            per_user[movie_id] = rating

    return result
