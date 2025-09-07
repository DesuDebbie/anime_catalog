import requests
import csv


def fetch_anilist_list(username):
    query = '''
    query ($username: String) {
      MediaListCollection(userName: $username, type: ANIME) {
        lists {
          name
          entries {
            media {
              title {
                romaji
              }
            }
          }
        }
      }
    }
    '''

    variables = {
        'username': username
    }

    url = 'https://graphql.anilist.co'
    response = requests.post(
        url, json={'query': query, 'variables': variables})

    if response.status_code != 200:
        print("Failed to fetch data from AniList.")
        return

    data = response.json()
    lists = data['data']['MediaListCollection']['lists']

    anime_data = []

    for list_group in lists:
        status = list_group['name']  # e.g., Completed, Planning, Dropped
        for entry in list_group['entries']:
            title = entry['media']['title']['romaji']
            anime_data.append((title, status))

    with open("anime_list.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "Status"])
        writer.writerows(anime_data)

    print(f"Saved {len(anime_data)} anime entries to anime_list.csv")


# Optional: only runs if this file is executed directly
if __name__ == "__main__":
    fetch_anilist_list("debbiedesu")
