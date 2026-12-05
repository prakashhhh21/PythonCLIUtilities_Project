# Project 02: Number Guessing Game & Word Counter

A single terminal-based Python CLI app with a main menu and two tools.

## Run

```bash
python number_word_tools.py
```

Requires Python 3.9+ (standard library only, no installs needed).

## Features

### 1. Number Guessing Game
- Pick a difficulty: Easy (1–50, 10 tries), Medium (1–100, 7 tries), or Hard (1–200, 8 tries).
- The game picks a random number; you guess and get **"Too high" / "Too low"** hints.
- Invalid input (letters, empty input, out-of-range numbers) is re-prompted gracefully.
- Winning shows your attempts and a score; you can replay or return to the menu.

### 2. Word Counter
- Enter the path of a `.txt` file and get:
  - Total words, unique words, total lines
  - Characters with and without spaces
  - Top 5 most frequent words (punctuation ignored, case-insensitive)
- Handles missing files, permission errors, non-UTF-8 files, and empty files
  with friendly messages instead of a crash.

## Project structure

```
number_word_tools.py   # the whole app: helpers, both features, main menu
sample.txt             # a sample file for testing the Word Counter
```
