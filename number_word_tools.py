"""
Project 02: Number Guessing Game & Word Counter
================================================
A single terminal-based CLI application with a main menu offering:

1. A Number Guessing Game (with difficulty levels, hints, and attempt tracking).
2. A File-Based Word Counter Tool (word/line/character counts + top 5 words).

Run it with:  python number_word_tools.py
"""

import random
from collections import Counter
from pathlib import Path

# ---------------------------------------------------------------------------
# Difficulty presets: (label, low, high, max_attempts)
# ---------------------------------------------------------------------------
DIFFICULTIES: dict[str, tuple[str, int, int, int]] = {
    "1": ("Easy", 1, 50, 10),
    "2": ("Medium", 1, 100, 7),
    "3": ("Hard", 1, 200, 8),
}


# ---------------------------------------------------------------------------
# Small, reusable input helpers
# ---------------------------------------------------------------------------
def ask_int(prompt: str, low: int, high: int) -> int:
    """Ask the user for an integer between low and high (inclusive).

    Re-prompts on empty input, non-numeric input, or out-of-range values,
    so the caller never has to worry about ValueError.
    """
    while True:
        raw = input(prompt).strip()
        if not raw:
            print("  Please enter a number (the field was empty).")
            continue
        try:
            value = int(raw)
        except ValueError:
            print(f"  '{raw}' is not a whole number. Try again.")
            continue
        if low <= value <= high:
            return value
        print(f"  {value} is out of range. Enter a number from {low} to {high}.")


def ask_choice(prompt: str, valid: tuple[str, ...]) -> str:
    """Ask for a menu choice until one of `valid` is typed (case-insensitive)."""
    while True:
        choice = input(prompt).strip().lower()
        if choice in valid:
            return choice
        print(f"  Please choose one of: {', '.join(valid)}")


# ---------------------------------------------------------------------------
# Feature 1: Number Guessing Game
# ---------------------------------------------------------------------------
def play_guessing_game() -> None:
    """Run one full round of the number guessing game."""
    print("\n--- Number Guessing Game ---")
    print("Choose a difficulty:")
    for key, (label, low, high, attempts) in DIFFICULTIES.items():
        print(f"  [{key}] {label}: guess 1-{high} in {attempts} attempts")

    choice = ask_choice("Your choice (1/2/3): ", ("1", "2", "3"))
    _label, low, high, max_attempts = DIFFICULTIES[choice]

    secret = random.randint(low, high)  # the number the player must find
    attempts = 0

    print(f"\nI picked a number between {low} and {high}. You have {max_attempts} attempts.")

    while attempts < max_attempts:
        remaining = max_attempts - attempts
        guess = ask_int(f"\nGuess ({remaining} left): ", low, high)
        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"\nCorrect! You got it in {attempts} attempt(s). "
                  f"Score: {max_attempts - attempts + 1}/{max_attempts} points.")
            return  # won: exit the round

    print(f"\nOut of attempts! The number was {secret}. Better luck next time.")


def guessing_game_menu() -> None:
    """Let the user play rounds until they return to the main menu."""
    while True:
        play_guessing_game()
        again = ask_choice("\nPlay again (p) or main menu (m)? ", ("p", "m"))
        if again == "m":
            return


# ---------------------------------------------------------------------------
# Feature 2: File-Based Word Counter
# ---------------------------------------------------------------------------
def analyze_text(text: str) -> dict:
    """Compute all word-counter statistics for a block of text.

    Returns a dict so the printing stays separate from the counting,
    which keeps both easy to test.
    """
    lines = text.splitlines()
    words = text.lower().split()  # case-insensitive words, split on any whitespace

    # Keep only alphabetic characters around each token so punctuation
    # like "hello," or "don't." does not distort the top-words list.
    cleaned = ["".join(ch for ch in word if ch.isalpha()) for word in words]
    cleaned = [word for word in cleaned if word]

    return {
        "total_words": len(words),
        "unique_words": len(set(cleaned)),
        "total_lines": len(lines),
        "chars_with_spaces": len(text),
        "chars_without_spaces": len(text.replace(" ", "").replace("\t", "")),
        "top_words": Counter(cleaned).most_common(5),
    }


def run_word_counter() -> None:
    """Prompt for a .txt file path and print its statistics."""
    print("\n--- Word Counter ---")
    path_text = input("Path to a .txt file: ").strip().strip("'\"")
    path = Path(path_text)

    if not path_text.lower().endswith(".txt"):
        print("  That does not look like a .txt file. Please provide a .txt path.")
        return

    try:
        # `with` guarantees the file is closed even if reading fails.
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"  File not found: '{path}'. Check the spelling and location.")
        return
    except PermissionError:
        print(f"  No permission to read '{path}'.")
        return
    except UnicodeDecodeError:
        print("  Could not read the file as UTF-8 text. Is it really a text file?")
        return

    if not text.strip():
        print("  The file is empty, so there is nothing to count.")
        return

    stats = analyze_text(text)
    print("\nResults:")
    print(f"  Total words:            {stats['total_words']}")
    print(f"  Unique words:           {stats['unique_words']}")
    print(f"  Total lines:            {stats['total_lines']}")
    print(f"  Characters (w/ spaces): {stats['chars_with_spaces']}")
    print(f"  Characters (no spaces): {stats['chars_without_spaces']}")
    print("  Top 5 most frequent words:")
    if stats["top_words"]:
        for word, count in stats["top_words"]:
            print(f"    {word}: {count}")
    else:
        print("    (no alphabetic words found)")


# ---------------------------------------------------------------------------
# Main menu
# ---------------------------------------------------------------------------
def main() -> None:
    """Entry point: show the main menu until the user chooses to quit."""
    print("=" * 50)
    print("  Project 02: Guessing Game & Word Counter")
    print("=" * 50)

    while True:
        print("\nMain menu:")
        print("  [1] Number Guessing Game")
        print("  [2] Word Counter (.txt files)")
        print("  [q] Quit")

        choice = ask_choice("Your choice: ", ("1", "2", "q"))
        if choice == "1":
            guessing_game_menu()
        elif choice == "2":
            run_word_counter()
        else:
            print("Goodbye!")
            return


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C / Ctrl+D should exit cleanly instead of dumping a traceback.
        print("\nGoodbye!")
