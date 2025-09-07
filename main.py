from anime_catalog import (
    show_anime_list_by_status,
    recommend_random_anime,
    recommend_based_on_anilist,
    add_anime_to_csv,
    search_anime_by_name,
    filter_anime_by_genre,
)


def show_menu():
    print("\nAnime Catalog")
    print("1. Show anime list by status")
    print("2. Recommend random anime from 'Planning'")
    print("3. Recommend based on AniList")
    print("4. Search anime by name")
    print("5. Add new anime")
    print("6. Filter anime by genre")
    print("7. Exit")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            show_anime_list_by_status()
        elif choice == "2":
            recommend_random_anime()
        elif choice == "3":
            recommend_based_on_anilist()
        elif choice == "4":
            search_anime_by_name()
        elif choice == "5":
            add_anime_to_csv()
        elif choice == "6":
            filter_anime_by_genre()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
