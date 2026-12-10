# Use Cases: WatchVault
 
![Use case diagram](use_case_diagram.png)
 
## UC1: Add Movie
 
- **Actor:** User
- **Requirement:** R1
- **Main steps:**
  1. User chooses `Add movie` in the main menu
  2. App asks for the title and the director
  3. App saves the new movie as unwatched
  4. App shows `"Movie added: <title> by <director>"`
- **Wrong input:**
  - Empty title: app shows "Title cannot be empty"
  - Empty director: app shows "Director cannot be empty"
 
## UC2: List Movies
 
- **Actor:** User
- **Requirement:** R2
- **Main steps:**
  1. User chooses `List movies` in the main menu
  2. App shows every movie with its number, watched mark, title, director, and rating
     (example: `1. [x] Inception - Christopher Nolan (5/5)`)
- **Wrong input:**
  - No movies saved yet: app shows "No movies yet"
 
## UC3: Filter Movies
 
- **Actor:** User
- **Requirement:** R3, R4, R5
- **Main steps:**
  1. User chooses `Filter movies` in the main menu
  2. App shows the filter menu: by collection, by director, by status
  3. User chooses one filter and types the value
     (collection name, part of a director name, or watched/unwatched)
  4. App shows the movies that match, in the same format as UC2
- **Wrong input:**
  - Menu choice not in the menu: app shows "Invalid choice"
  - Collection name not found: app shows "Collection not found"
  - Empty director word: app shows "Director cannot be empty"
  - Status choice is not 1 or 2: app shows "Please choose 1 or 2"
  - No movie matches: app shows "No movies found"
 
## UC4: Toggle Watched Status
 
- **Actor:** User
- **Requirement:** R6
- **Main steps:**
  1. User chooses `Toggle watched status` in the main menu
  2. App asks for the movie number
  3. App changes the movie from unwatched to watched, or from watched to unwatched
  4. App shows `"Movie <n> marked as watched"` or `"Movie <n> marked as unwatched"`
- **Wrong input:**
  - Not a number: app shows "Please enter a number"
  - Number not found: app shows "Movie not found"
 
## UC5: Rate Movie
 
- **Actor:** User
- **Requirement:** R7
- **Main steps:**
  1. User chooses `Rate movie` in the main menu
  2. App asks for the movie number and the rating
  3. App saves the rating on the movie
  4. App shows `"Movie <n> rated <rating>/5"`
- **Wrong input:**
  - Number or rating is not a number: app shows "Please enter a number"
  - Movie number not found: app shows "Movie not found"
  - Movie is not watched yet: app shows "Only watched movies can be rated"
  - Rating below 1 or above 5: app shows "Rating must be between 1 and 5"
 
## UC6: Delete Movie
 
- **Actor:** User
- **Requirement:** R8
- **Main steps:**
  1. User chooses `Delete movie` in the main menu
  2. App asks for the movie number
  3. App removes the movie from the list and from every collection
  4. App shows `"Movie <n> deleted: <title>"`
- **Wrong input:**
  - Not a number: app shows "Please enter a number"
  - Number not found: app shows "Movie not found"
 
## UC7: Pick Movie of the Day
 
- **Actor:** User
- **Requirement:** R9
- **Main steps:**
  1. User chooses `Movie of the day` in the main menu
  2. App picks one movie from the unwatched movies
  3. App shows `"Movie of the day: <title> by <director>"`
- **Wrong input:**
  - No unwatched movie: app shows "No unwatched movies available"
 
## UC8: Create Collection
 
- **Actor:** User
- **Requirement:** R10
- **Main steps:**
  1. User chooses `Collections` in the main menu, then `Create collection`
  2. App asks for the collection name
  3. App saves the new empty collection
  4. App shows `"Collection created: <name>"`
- **Wrong input:**
  - Empty name: app shows "Collection name cannot be empty"
  - Name already used (not case-sensitive): app shows "Collection already exists"
 
## UC9: Delete Collection
 
- **Actor:** User
- **Requirement:** R11
- **Main steps:**
  1. User chooses `Collections` in the main menu, then `Delete collection`
  2. App asks for the collection name
  3. App removes the collection (the movies stay in the movie list)
  4. App shows `"Collection deleted: <name>"`
- **Wrong input:**
  - Collection name not found: app shows "Collection not found"
 
## UC10: List Collections
 
- **Actor:** User
- **Requirement:** R12
- **Main steps:**
  1. User chooses `Collections` in the main menu, then `List collections`
  2. App shows every collection with its movie count
     (example: `Favorites (3 movies)`)
- **Wrong input:**
  - No collections yet: app shows "No collections yet"
 
## UC11: Add Movie to Collection
 
- **Actor:** User
- **Requirement:** R13
- **Main steps:**
  1. User chooses `Collections` in the main menu, then `Add movie to collection`
  2. App asks for the movie number and the collection name
  3. App adds the movie to the collection
  4. App shows `"Movie <n> added to <name>"`
- **Wrong input:**
  - Movie number is not a number: app shows "Please enter a number"
  - Movie number not found: app shows "Movie not found"
  - Collection name not found: app shows "Collection not found"
  - Movie already in the collection: app shows "Movie is already in this collection"
 
## UC12: Remove Movie from Collection
 
- **Actor:** User
- **Requirement:** R14
- **Main steps:**
  1. User chooses `Collections` in the main menu, then `Remove movie from collection`
  2. App asks for the movie number and the collection name
  3. App removes the movie from the collection (the movie stays in the movie list)
  4. App shows `"Movie <n> removed from <name>"`
- **Wrong input:**
  - Movie number is not a number: app shows "Please enter a number"
  - Movie number not found: app shows "Movie not found"
  - Collection name not found: app shows "Collection not found"
  - Movie is not in the collection: app shows "Movie is not in this collection"
 
## UC13: Load Data
 
- **Actor:** User
- **Requirement:** R15
- **Main steps:**
  1. User starts the app
  2. App reads `watchvault.json`
  3. App loads the saved movies and collections
  4. App shows the main menu with the data from the last session
- **Wrong input:**
  - File does not exist (first run): app starts with empty data
  - File is damaged and cannot be read: app shows "Data file is damaged, starting with empty data"
 
## UC14: Save Data
 
- **Actor:** User
- **Requirement:** R15
- **Main steps:**
  1. User changes data (UC1, UC4, UC5, UC6, UC8, UC9, UC11, or UC12) or chooses `Exit` in the main menu
  2. App writes all movies and collections to `watchvault.json`
  3. On `Exit`, app shows "Data saved. Bye!" and closes
- **Wrong input:**
  - File cannot be written (for example, no permission): app shows "Cannot save data" and keeps running