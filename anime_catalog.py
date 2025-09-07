import csv
import random
import requests

CSV_FILE = "anime_list.csv"


def load_anime_list():
    with open(CSV_FILE, newline="", encoding="utf-8") as csvfile:
        return list(csv.DictReader(csvfile))


def show_anime_list_by_status():
    anime_list = load_anime_list()
    status = input("Enter status (Completed, Watching, Planning): ")
    found = [anime for anime in anime_list if anime["Status"].lower()
             == status.lower()]
    if found:
        for anime in found:
            print(f"- {anime['Title']} ({anime['Genre']})")
    else:
        print("No anime found with that status.")


def recommend_random_anime():
    anime_list = load_anime_list()
    planning = [anime for anime in anime_list if anime["Status"].lower()
                == "planning"]
    if planning:
        anime = random.choice(planning)
        print(f"How about watching: {anime['Title']} ({anime['Genre']})")
    else:
        print("No anime found in Planning.")


def recommend_based_on_anilist():
    username = input("Enter your AniList username: ")
    query = """
    query ($userName: String) {
      MediaListCollection(userName: $userName, type: ANIME, status: PLANNING) {
        lists {
          entries {
            media {
              title {
                romaji
              }
              genres
            }
          }
        }
      }
    }
    """
    response = requests.post(
        "https://graphql.anilist.co",
        json={"query": query, "variables": {"userName": username}},
    )
    data = response.json()
    try:
        entries = data["data"]["MediaListCollection"]["lists"][0]["entries"]
        if entries:
            anime = random.choice(entries)["media"]
            title = anime["title"]["romaji"]
            genres = ", ".join(anime["genres"])
            print(f"How about: {title} ({genres})")
        else:
            print("No anime found in Planning on AniList.")
    except:
        print("Error fetching from AniList. Check the username.")


def search_anime_by_name():
    anime_list = load_anime_list()
    name = input("Enter part of the anime name: ").lower()
    found = [anime for anime in anime_list if name in anime["Title"].lower()]
    if found:
        for anime in found:
            print(f"- {anime['Title']} ({anime['Genre']}) [{anime['Status']}]")
    else:
        print("No anime found with that name.")


def add_anime_to_csv():
    title = input("Enter anime title: ")
    genre = input("Enter genre: ")
    status = input("Enter status (Completed, Watching, Planning): ")
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow([title, genre, status])
    print(f"{title} added to catalog.")


def filter_anime_by_genre():
    anime_list = load_anime_list()
    genre = input("Enter genre: ").lower()
    found = [anime for anime in anime_list if genre in anime["Genre"].lower()]
    if found:
        for anime in found:
            print(f"- {anime['Title']} ({anime['Status']})")
    else:
        print("No anime found with that genre.")
