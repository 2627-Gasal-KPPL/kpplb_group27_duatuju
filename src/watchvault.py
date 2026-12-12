import json
import os
import datetime

DATA_FILE = "watchvault.json"


SEED_MOVIES = [
    ("Inception", "Christopher Nolan"),
    ("Interstellar", "Christopher Nolan"),
    ("The Dark Knight", "Christopher Nolan"),
    ("The Godfather", "Francis Ford Coppola"),
    ("Pulp Fiction", "Quentin Tarantino"),
    ("Fight Club", "David Fincher"),
    ("Forrest Gump", "Robert Zemeckis"),
    ("Gladiator", "Ridley Scott"),
    ("The Matrix", "The Wachowskis"),
    ("Parasite", "Bong Joon-ho"),
]


def new_data():
    movies = []
    for title, director in SEED_MOVIES:
        movies.append({
            "title": title,
            "director": director,
            "watched": False,
            "rating": 0,
            "collections": [],
        })
    return {"movies": movies, "collections": []}


def load_data():
    if not os.path.exists(DATA_FILE):
        return new_data()
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception:
        print("Data file is damaged, starting with empty data")
        return {"movies": [], "collections": []}
    if "movies" not in data:
        data["movies"] = []
    if "collections" not in data:
        data["collections"] = []
    for m in data["movies"]:
        if "collections" not in m:
            m["collections"] = []
        if "watched" not in m:
            m["watched"] = False
        if "rating" not in m:
            m["rating"] = 0
    return data


def save_data(data):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except Exception:
        print("Cannot save data")
        return False


def find_collection(data, name):
    lower = name.lower()
    for c in data["collections"]:
        if c.lower() == lower:
            return c
    return None


def format_rating(rating):
    if rating == 0:
        return "-/5"
    return "%d/5" % rating


def ask_number(prompt):
    text = input(prompt).strip()
    if not text.isdigit():
        print("Please enter a number")
        return None
    return int(text)


def show_movie(data, index):
    m = data["movies"][index]
    mark = "[x]" if m["watched"] else "[ ]"
    print("%d. %s %s - %s (%s)" % (
        index + 1, mark, m["title"], m["director"], format_rating(m["rating"])))


# Main menu actions

def add_movie(data):
    title = input("Title: ").strip()
    if not title:
        print("Title cannot be empty")
        return
    director = input("Director: ").strip()
    if not director:
        print("Director cannot be empty")
        return
    data["movies"].append({
        "title": title,
        "director": director,
        "watched": False,
        "rating": 0,
        "collections": [],
    })
    save_data(data)
    print("Movie added: %s by %s" % (title, director))


def list_movies(data):
    if not data["movies"]:
        print("No movies yet")
        return
    print()
    for i in range(len(data["movies"])):
        show_movie(data, i)


def filter_movies(data):
    print()
    print("1. By collection")
    print("2. By director")
    print("3. By status")
    print()
    choice = input("Choose 1/2/3: ").strip()
    if choice == "1":
        name = input("Collection name: ").strip()
        actual = find_collection(data, name)
        if actual is None:
            print("Collection not found")
            return
        indices = [i for i in range(len(data["movies"]))
                   if actual in data["movies"][i]["collections"]]
    elif choice == "2":
        word = input("Director name: ").strip()
        if not word:
            print("Director cannot be empty")
            return
        needle = word.lower()
        indices = [i for i in range(len(data["movies"]))
                   if needle in data["movies"][i]["director"].lower()]
    elif choice == "3":
        print()
        print("1. Watched")
        print("2. Unwatched")
        print()
        status = input("Choose 1/2: ").strip()
        if status == "1":
            indices = [i for i in range(len(data["movies"]))
                       if data["movies"][i]["watched"]]
        elif status == "2":
            indices = [i for i in range(len(data["movies"]))
                       if not data["movies"][i]["watched"]]
        else:
            print("Please choose 1 or 2")
            return
    else:
        print("Invalid choice")
        return
    if not indices:
        print("No movies found")
        return
    print()
    for i in indices:
        show_movie(data, i)


def toggle_watched(data):
    n = ask_number("Movie number: ")
    if n is None:
        return
    if n < 1 or n > len(data["movies"]):
        print("Movie not found")
        return
    movie = data["movies"][n - 1]
    movie["watched"] = not movie["watched"]
    save_data(data)
    if movie["watched"]:
        print("Movie %d marked as watched" % n)
    else:
        print("Movie %d marked as unwatched" % n)


def rate_movie(data):
    n = ask_number("Movie number: ")
    if n is None:
        return
    r = ask_number("Rating (1-5): ")
    if r is None:
        return
    if n < 1 or n > len(data["movies"]):
        print("Movie not found")
        return
    movie = data["movies"][n - 1]
    if not movie["watched"]:
        print("Only watched movies can be rated")
        return
    if r < 1 or r > 5:
        print("Rating must be between 1 and 5")
        return
    movie["rating"] = r
    save_data(data)
    print("Movie %d rated %d/5" % (n, r))


def delete_movie(data):
    n = ask_number("Movie number: ")
    if n is None:
        return
    if n < 1 or n > len(data["movies"]):
        print("Movie not found")
        return
    removed = data["movies"].pop(n - 1)
    save_data(data)
    print("Movie %d deleted: %s" % (n, removed["title"]))


def movie_of_day(data):
    unwatched = [m for m in data["movies"] if not m["watched"]]
    if not unwatched:
        print("No unwatched movies available")
        return
    today = datetime.date.today().toordinal()
    pick = unwatched[today % len(unwatched)]
    print()
    print("Movie of the day: %s by %s" % (pick["title"], pick["director"]))


# Collections submenu actions

def create_collection(data):
    name = input("Collection name: ").strip()
    if not name:
        print("Collection name cannot be empty")
        return
    if find_collection(data, name) is not None:
        print("Collection already exists")
        return
    data["collections"].append(name)
    save_data(data)
    print("Collection created: %s" % name)


def delete_collection(data):
    name = input("Collection name: ").strip()
    actual = find_collection(data, name)
    if actual is None:
        print("Collection not found")
        return
    data["collections"].remove(actual)
    for m in data["movies"]:
        if actual in m["collections"]:
            m["collections"].remove(actual)
    save_data(data)
    print("Collection deleted: %s" % actual)


def list_collections(data):
    if not data["collections"]:
        print("No collections yet")
        return
    print()
    for name in data["collections"]:
        count = 0
        for m in data["movies"]:
            if name in m["collections"]:
                count += 1
        if count == 1:
            print("%s (1 movie)" % name)
        else:
            print("%s (%d movies)" % (name, count))


def add_movie_to_collection(data):
    n = ask_number("Movie number: ")
    if n is None:
        return
    if n < 1 or n > len(data["movies"]):
        print("Movie not found")
        return
    name = input("Collection name: ").strip()
    actual = find_collection(data, name)
    if actual is None:
        print("Collection not found")
        return
    movie = data["movies"][n - 1]
    if actual in movie["collections"]:
        print("Movie is already in this collection")
        return
    movie["collections"].append(actual)
    save_data(data)
    print("Movie %d added to %s" % (n, actual))


def remove_movie_from_collection(data):
    n = ask_number("Movie number: ")
    if n is None:
        return
    if n < 1 or n > len(data["movies"]):
        print("Movie not found")
        return
    name = input("Collection name: ").strip()
    actual = find_collection(data, name)
    if actual is None:
        print("Collection not found")
        return
    movie = data["movies"][n - 1]
    if actual not in movie["collections"]:
        print("Movie is not in this collection")
        return
    movie["collections"].remove(actual)
    save_data(data)
    print("Movie %d removed from %s" % (n, actual))


def collections_menu(data):
    while True:
        print()
        print("Collections menu:")
        print("1. Create collection")
        print("2. Delete collection")
        print("3. List collections")
        print("4. Add movie to collection")
        print("5. Remove movie from collection")
        print("6. Back to main menu")
        print()
        choice = input("Choose 1-6: ").strip()
        if choice == "1":
            create_collection(data)
        elif choice == "2":
            delete_collection(data)
        elif choice == "3":
            list_collections(data)
        elif choice == "4":
            add_movie_to_collection(data)
        elif choice == "5":
            remove_movie_from_collection(data)
        elif choice == "6":
            return
        else:
            print("Invalid choice")


# Main loop

def main():
    print()
    print("Welcome to WatchVault")
    print()
    data = load_data()
    while True:
        print()
        print("Main menu:")
        print("1. Add movie")
        print("2. List movies")
        print("3. Filter movies")
        print("4. Toggle watched status")
        print("5. Rate movie")
        print("6. Delete movie")
        print("7. Movie of the day")
        print("8. Collections")
        print("9. Exit")
        print()
        choice = input("Choose 1-9: ").strip()
        if choice == "1":
            add_movie(data)
        elif choice == "2":
            list_movies(data)
        elif choice == "3":
            filter_movies(data)
        elif choice == "4":
            toggle_watched(data)
        elif choice == "5":
            rate_movie(data)
        elif choice == "6":
            delete_movie(data)
        elif choice == "7":
            movie_of_day(data)
        elif choice == "8":
            collections_menu(data)
        elif choice == "9":
            if save_data(data):
                print()
                print("Data saved. Bye!")
                break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()