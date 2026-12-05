# Project memory

## Product intent & audience

- Terminal-based Python CLI educational project ("Project 02") with two tools in one main menu: a Number Guessing Game and a File-Based Word Counter, plus exit option.
- Target audience appears to be Python beginners; code is intentionally simple, clean, and well-documented.
- Delivered as a single self-contained file `number_word_tools.py` with an included `README.md` and `sample.txt` for testing; no database, everything runs locally (Python 3.9+, no installs).

## Brand personality & voice

- Friendly, encouraging, tutorial-style tone — clear success/error messages, no tracebacks shown to the user.
- Tool is learning-oriented: emphasis on readability over cleverness.

## Visual design & UX direction

- Pure terminal text UI; menu-driven navigation (numbers to choose options).
- Graceful input validation loops: re-prompt on empty input, letters, out-of-range values; invalid guesses do not consume attempts.
- Helpful hints: "Too high"/"Too low" for guessing; specific messages for non-`.txt` paths, missing files, encoding issues, and empty files.
- Handles Ctrl+C / Ctrl+D with a clean "Goodbye!" exit instead of crashing.
- Case-insensitive, punctuation-stripped word counting; top-5 frequent words displayed.

## Decisions, constraints & rationale

- Single-file CLI chosen per spec — self-contained and easy for beginners to run and read.
- Difficulty levels: Easy (1–50, 10 tries), Medium (1–100, 7), Hard (1–200, 8).
- Uses `with open(..., encoding="utf-8")` for safe file handling; type hints, docstrings, modular functions, and `if __name__ == "__main__":` guard are required code conventions.
- Workspace originally contained an empty Node starter; Python files were added alongside it intentionally.
- Verified feature set via terminal test runs: non-`.txt` rejection, missing file handling, invalid guess handling, hint correctness, clean exits.

## Open questions & assumptions

- Assumes single-player guessing game; no persistence of scores across sessions.
- UTF-8 encoding assumed for input files; other encodings degrade to a friendly error rather than auto-detection.
- Menu choices and difficulty tuning (attempt counts, ranges) are defaults that may need adjustment from user feedback.