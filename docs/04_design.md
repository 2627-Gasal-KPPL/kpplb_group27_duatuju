# Design: WatchVault

## Menus

WatchVault uses menus. The user types the number of a menu item and presses Enter.
Any other input shows "Invalid choice" and the menu appears again.

### Main menu

| Choice | Menu item             | What it does                          | Use case |
| ------ | --------------------- | ------------------------------------- | -------- |
| `1`    | Add movie             | Add a movie with a title and director | UC1      |
| `2`    | List movies           | Show all movies                       | UC2      |
| `3`    | Filter movies         | Open the filter menu                  | UC3      |
| `4`    | Toggle watched status | Mark a movie as watched or unwatched  | UC4      |
| `5`    | Rate movie            | Give a watched movie a rating of 1-5  | UC5      |
| `6`    | Delete movie          | Delete a movie by its number          | UC6      |
| `7`    | Movie of the day      | Pick one unwatched movie              | UC7      |
| `8`    | Collections           | Open the collection menu              | UC8-UC12 |
| `0`    | Exit                  | Save and close the app                | UC14     |

### Filter menu

| Choice | Menu item       | Example input                         |
| ------ | --------------- | ------------------------------------- |
| `1`    | By collection   | `Favorites`                           |
| `2`    | By director     | `nolan` (partial, not case-sensitive) |
| `3`    | By watch status | `1` watched, `2` unwatched            |
| `0`    | Back            | -                                     |

### Collection menu

| Choice | Menu item                    | What it does                           | Use case |
| ------ | ---------------------------- | -------------------------------------- | -------- |
| `1`    | Create collection            | Create a new empty collection          | UC8      |
| `2`    | Delete collection            | Delete a collection (movies stay)      | UC9      |
| `3`    | List collections             | Show all collections with movie counts | UC10     |
| `4`    | Add movie to collection      | Add a movie by its number              | UC11     |
| `5`    | Remove movie from collection | Remove a movie by its number           | UC12     |
| `0`    | Back                         | Return to the main menu                | -        |

### Screen example

```
=== WatchVault ===
1. Add movie
2. List movies
...
0. Exit
Choose: 1
Title: Inception
Director: Christopher Nolan
Movie added: Inception by Christopher Nolan
```

## Data Storage

All data is saved in one JSON file, `watchvault.json`, next to the app.
The app loads it when it starts and saves it after every change.

```json
{
  "next_id": 3,
  "movies": [
    {"id": 1, "title": "Inception", "director": "Christopher Nolan", "watched": true, "rating": 5},
    {"id": 2, "title": "Interstellar", "director": "Christopher Nolan", "watched": false, "rating": null}
  ],
  "collections": [
    {"name": "Favorites", "movie_ids": [1]}
  ]
}
```

| Field       | Type          | Meaning                                                                         |
| ----------- | ------------- | ------------------------------------------------------------------------------- |
| `id`        | number        | Fixed ID of a movie. It never changes and is never reused                       |
| `title`     | text          | Movie title                                                                     |
| `director`  | text          | Director name                                                                   |
| `watched`   | true / false  | Watch status. New movies start as `false`                                       |
| `rating`    | 1-5 or `null` | Rating. `null` if not rated. Reset to `null` when the movie is marked unwatched |
| `name`      | text          | Collection name (unique, not case-sensitive)                                    |
| `movie_ids` | list of `id`  | Movies in the collection                                                        |

Design decisions:

- The number the user sees in a list (1, 2, 3, ...) is the position in the list.
  A collection stores the fixed `id`, so it stays correct after a movie is deleted.
- When a movie is deleted, its `id` is also removed from every collection.
- "Movie of the day" is picked with the current date as the random seed,
  so the same movie is shown all day while the unwatched list does not change.
- If the file is missing, the app starts with empty data.
  If the file is damaged, the app shows a message, renames it to `watchvault.json.bak`, and starts with empty data.

## Code Structure

The code is in `src/watchvault.py`.

| Function                   | Job                                                        | Req             |
| -------------------------- | ---------------------------------------------------------- | --------------- |
| `main()`                   | Load data, show the main menu in a loop, save and exit     | R15             |
| `load_data()`              | Read `watchvault.json`, handle missing or damaged file     | R15             |
| `save_data()`              | Write movies and collections to `watchvault.json`          | R15             |
| `add_movie()`              | Ask title and director, add an unwatched movie             | R1              |
| `list_movies()`            | Show all movies                                            | R2              |
| `filter_menu()`            | Show the filter menu and call the chosen filter            | R3, R4, R5      |
| `filter_by_collection()`   | Show movies in one collection                              | R3              |
| `filter_by_director()`     | Show movies whose director contains the word               | R4              |
| `filter_by_status()`       | Show watched or unwatched movies                           | R5              |
| `toggle_watched()`         | Switch the watched status of a movie                       | R6              |
| `rate_movie()`             | Save a rating of 1-5 on a watched movie                    | R7              |
| `delete_movie()`           | Delete a movie and remove it from collections              | R8              |
| `movie_of_the_day()`       | Pick one unwatched movie                                   | R9              |
| `collection_menu()`        | Show the collection menu and call the chosen function      | R10-R14         |
| `create_collection()`      | Create a new collection                                    | R10             |
| `delete_collection()`      | Delete a collection                                        | R11             |
| `list_collections()`       | Show collections with movie counts                         | R12             |
| `add_to_collection()`      | Add a movie to a collection                                | R13             |
| `remove_from_collection()` | Remove a movie from a collection                           | R14             |
| `print_movies()`           | Helper: print a list of movies in one format               | R2-R5           |
| `ask_number()`             | Helper: read a number, show "Please enter a number" if not | R6-R8, R13, R14 |
| `find_collection()`        | Helper: find a collection by name (not case-sensitive)     | R3, R9-R14      |

## Traceability

| Requirement | Use case | Menu path                             | Function(s)                |
| ----------- | -------- | ------------------------------------- | -------------------------- |
| R1          | UC1      | Main `1`                              | `add_movie()`              |
| R2          | UC2      | Main `2`                              | `list_movies()`            |
| R3          | UC3      | Main `3` then `1`                     | `filter_by_collection()`   |
| R4          | UC3      | Main `3` then `2`                     | `filter_by_director()`     |
| R5          | UC3      | Main `3` then `3`                     | `filter_by_status()`       |
| R6          | UC4      | Main `4`                              | `toggle_watched()`         |
| R7          | UC5      | Main `5`                              | `rate_movie()`             |
| R8          | UC6      | Main `6`                              | `delete_movie()`           |
| R9          | UC7      | Main `7`                              | `movie_of_the_day()`       |
| R10         | UC8      | Main `8` then `1`                     | `create_collection()`      |
| R11         | UC9      | Main `8` then `2`                     | `delete_collection()`      |
| R12         | UC10     | Main `8` then `3`                     | `list_collections()`       |
| R13         | UC11     | Main `8` then `4`                     | `add_to_collection()`      |
| R14         | UC12     | Main `8` then `5`                     | `remove_from_collection()` |
| R15         | UC13     | Automatic (app start)                 | `load_data()`              |
| R15         | UC14     | Automatic (after change) and Main `0` | `save_data()`              |
