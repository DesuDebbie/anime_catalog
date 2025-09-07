# anime_picker.py

import csv
import random


def load_anime_list(filename="anime_list.csv"):
    anime_list = []
    with open(filename, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            anime_list.append({"title": row["Title"], "status": row["Status"]})
    return anime_list


def filter_by_status(anime_list, status_filter):
    return [anime for anime in anime_list if anime["status"].lower() == status_filter.lower()]


def pick_random_anime(anime_list):
    if not anime_list:
        return None
    return random.choice(anime_list)


if __name__ == "__main__":
    anime_list = load_anime_list()

    print("Filter by status (e.g. Completed, Planning, Dropped, Watching, Paused):")
    user_input = input("Leave empty to include all: ").strip()

    if user_input:
        anime_list = filter_by_status(anime_list, user_input)

    chosen = pick_random_anime(anime_list)

    if chosen:
        print(f"\n✨ Your random anime: {chosen['title']} [{chosen['status']}]")
    else:
        print("\nNo anime found with that filter.")
