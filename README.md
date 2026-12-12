# WatchVault

A simple movie collection app for the terminal.

## Members

- Muhammad Fajrul Hakam (NRP: 5025251050)
- Galih Arsandy Tawakal (NRP: 5025251074)

## How to Run

Needs Python 3.10 or newer. No external libraries required.

...
python src/watchvault.py
...

The app saves data to `watchvault.json` in the same folder.

## Example

...
Welcome to WatchVault

Main menu:

1. Add movie
2. List movies
3. Filter movies
   ...
4. Exit

Choose 1-9: 1
Title: Inception
Director: Christopher Nolan
Movie added: Inception by Christopher Nolan

Main menu:
...
Choose 1-9: 2

1. [ ] Inception - Christopher Nolan (-/5)

Main menu:
...
Choose 1-9: 9

Data saved. Bye!
...

## Wrong Input

The app never crashes on wrong input. Examples:

- Choosing a menu number outside the range shows `Invalid choice`.
- Entering `abc` instead of a movie number shows `Please enter a number`.
- Rating a movie that is not watched shows `Only watched movies can be rated`.
