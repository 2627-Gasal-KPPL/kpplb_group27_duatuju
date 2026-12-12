# Design: WatchVault

## Menus

WatchVault uses menus. The user types the number of a menu item and presses Enter.
Any other input shows "Invalid choice" and the menu appears again.

### Main menu

| Choice | Menu item             | What it does                          | Use case |
| ------ | --------------------- | ------------------------------------- | -------- |
| `1`    | Add movie             | Add a movie with a title and director | UC1      |
| `2`    | List movies           | Show all movies                       | UC2      |
| `3`    | Filter movies         | Ask for a filter, then show the match | UC3      |
| `4`    | Toggle watched status | Mark a movie as watched or unwatched  | UC4      |
| `5`    | Rate movie            | Give a watched movie a rating of 1-5  | UC5      |
| `6`    | Delete movie          | Delete a movie by its number          | UC6      |
| `7`    | Movie of the day      | Pick one unwatched movie              | UC7      |
| `8`    | Collections           | Open the collections menu             | UC8-UC12 |
| `9`    | Exit                  | Save and close the app                | UC14     |

### Filter menu (after main menu `3`)

| Choice | Menu item  | Then the app asks for                           |
| ------ | ---------- | ----------------------------------------------- |
| `1`    | By collection | Collection name, for example `Favorites`     |
| `2`    | By director   | Part of a director name, for example `nolan` (not case-sensitive) |
| `3`    | By status     | `1` Watched or `2` Unwatched                 |

The filter menu has no Back item. A choice outside 1-3 shows "Invalid choice" and returns to the main menu.

### Collections menu (after main menu `8`)

| Choice | Menu item                    | What it does                           | Use case |
| ------ | ---------------------------- | -------------------------------------- | -------- |
| `1`    | Create collection            | Create a new empty collection          | UC8      |
| `2`    | Delete collection            | Delete a collection (movies stay)      | UC9      |
| `3`    | List collections             | Show all collections with movie counts | UC10     |
| `4`    | Add movie to collection      | Add a movie by its number              | UC11     |
| `5`    | Remove movie from collection | Remove a movie by its number           | UC12     |
| `6`    | Back to main menu            | Return to the main menu                | -        |

### Screen example

```
Welcome to WatchVault

Main menu:
1. Add movie
2. List movies
...
9. Exit

Choose 1-9: 2

1. [ ] Inception - Christopher Nolan (-/5)
2. [x] Interstellar - Christopher Nolan (5/5)
```

A movie is shown as `number. [watched mark] title - director (rating)`.
`[x]` means watched, `[ ]` means unwatched, and `-/5` means not rated yet.

## Data Storage

All data is saved in one JSON file, `watchvault.json`, in the folder where the app is run.
The app loads it when it starts and saves it after every change.

```json
{
  "movies": [
    {
      "title": "Inception",
      "director": "Christopher Nolan",
      "watched": true,
      "rating": 5,
      "collections": ["Favorites"]
    },
    {
      "title": "Interstellar",
      "director": "Christopher Nolan",
      "watched": false,
      "rating": 0,
      "collections": []
    }
  ],
  "collections": ["Favorites"]
}
```

| Field         | Type         | Meaning                                                         |
| ------------- | ------------ | --------------------------------------------------------------- |
| `title`       | text         | Movie title                                                     |
| `director`    | text         | Director name                                                   |
| `watched`     | true / false | Watch status. New movies start as `false`                       |
| `rating`      | 0-5          | Rating. `0` means not rated yet                                 |
| `collections` | list of text | Names of the collections this movie belongs to                  |
| `collections` (top level) | list of text | Names of all collections. Each name is unique (not case-sensitive) |

Design decisions:

- The number the user sees in a list (1, 2, 3, ...) is the position of the movie in the `movies` list.
  The numbers change when a movie is deleted.
- A movie stores the names of its collections. The top-level `collections` list stores every collection name,
  including empty ones.
- Deleting a movie removes it together with its collection names, so nothing else needs to be cleaned.
  Deleting a collection also removes its name from every movie.
- A rating is only given to a watched movie. The rating stays if the movie is marked as unwatched later.
- "Movie of the day" uses today's date to pick one movie from the unwatched movies,
  so the same movie is shown all day as long as the unwatched list does not change, and it can change on the next day.
- If `watchvault.json` does not exist (first run), the app starts with 10 sample movies, all unwatched.
- If the file is damaged, the app shows "Data file is damaged, starting with empty data" and starts with empty data.
  The damaged file is replaced at the next save.
- If a movie in the file lacks `watched`, `rating`, or `collections`, the app fills in the default value.
- If the file cannot be written, the app shows "Cannot save data" and keeps running.
  When this happens on Exit, the app does not close.

## Code Structure

The code is in `src/watchvault.py`.

| Function                         | Job                                                              | Req             |
| -------------------------------- | ---------------------------------------------------------------- | --------------- |
| `main()`                         | Load data, show the main menu in a loop, save and exit           | R15             |
| `new_data()`                     | Create the first-run data with the sample movies                 | R15             |
| `load_data()`                    | Read `watchvault.json`, handle missing or damaged file           | R15             |
| `save_data()`                    | Write movies and collections to `watchvault.json`                | R15             |
| `add_movie()`                    | Ask title and director, add an unwatched movie                   | R1              |
| `list_movies()`                  | Show all movies                                                  | R2              |
| `filter_movies()`                | Ask for a filter (collection, director, status) and show matches | R3, R4, R5      |
| `toggle_watched()`               | Switch the watched status of a movie                             | R6              |
| `rate_movie()`                   | Save a rating of 1-5 on a watched movie                          | R7              |
| `delete_movie()`                 | Delete a movie by its number                                     | R8              |
| `movie_of_day()`                 | Pick one unwatched movie by today's date                         | R9              |
| `collections_menu()`             | Show the collections menu and call the chosen function           | R10-R14         |
| `create_collection()`            | Create a new collection                                          | R10             |
| `delete_collection()`            | Delete a collection and remove it from movies                    | R11             |
| `list_collections()`             | Show collections with movie counts                               | R12             |
| `add_movie_to_collection()`      | Add a movie to a collection                                      | R13             |
| `remove_movie_from_collection()` | Remove a movie from a collection                                 | R14             |
| `show_movie()`                   | Helper: print one movie in the list format                       | R2-R5           |
| `format_rating()`                | Helper: turn a rating into `4/5` or `-/5`                        | R2-R5, R7       |
| `ask_number()`                   | Helper: read a number, show "Please enter a number" if not       | R6-R8, R13, R14 |
| `find_collection()`              | Helper: find a collection by name (not case-sensitive)           | R3, R10-R14     |

## Traceability

| Requirement | Use case | Menu path                              | Function(s)                      |
| ----------- | -------- | -------------------------------------- | -------------------------------- |
| R1          | UC1      | Main `1`                               | `add_movie()`                    |
| R2          | UC2      | Main `2`                               | `list_movies()`                  |
| R3          | UC3      | Main `3` then `1`                      | `filter_movies()`                |
| R4          | UC3      | Main `3` then `2`                      | `filter_movies()`                |
| R5          | UC3      | Main `3` then `3`                      | `filter_movies()`                |
| R6          | UC4      | Main `4`                               | `toggle_watched()`               |
| R7          | UC5      | Main `5`                               | `rate_movie()`                   |
| R8          | UC6      | Main `6`                               | `delete_movie()`                 |
| R9          | UC7      | Main `7`                               | `movie_of_day()`                 |
| R10         | UC8      | Main `8` then `1`                      | `create_collection()`            |
| R11         | UC9      | Main `8` then `2`                      | `delete_collection()`            |
| R12         | UC10     | Main `8` then `3`                      | `list_collections()`             |
| R13         | UC11     | Main `8` then `4`                      | `add_movie_to_collection()`      |
| R14         | UC12     | Main `8` then `5`                      | `remove_movie_from_collection()` |
| R15         | UC13     | Automatic (app start)                  | `load_data()`, `new_data()`      |
| R15         | UC14     | Automatic (after change) and Main `9`  | `save_data()`                    |
