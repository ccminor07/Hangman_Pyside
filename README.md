# Hangman

A Hangman game built with Python and PySide6. Choose a difficulty, then guess a letter or the whole word using the text box or the on-screen keyboard.

## Features

- Easy, Normal, and Hard difficulty levels
- Random word selection
- Letter guesses and whole-word guesses
- Mistake counter and wrong-letter display
- On-screen letter keyboard with color feedback
- Backspace button for correcting the text box
- Win and loss screens, with an option to play again

The current version shows the number of mistakes; a graphical Hangman drawing has not been added yet.

## Requirements

- Python 3
- PySide6

## Run the game

From the project folder, create and activate a virtual environment, then install PySide6:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install PySide6
```

Start the game from the project folder with:

```bash
python src/main.py
```

If you already have the virtual environment set up, activate it and run `python src/main.py`.

On Windows, activate the environment with `.venv\Scripts\activate` instead of the `source` command.

## How to play

1. Select **Play Game** and choose a difficulty.
2. Enter a letter or a whole-word guess in the text box, or click letters on the on-screen keyboard.
3. Submit with the **Enter** button or the Enter key. Use **Delete** to remove the character before the cursor.
4. Find the word before reaching six mistakes. Choose **Play Again** to start another round.

## Project files

- `src/main.py` starts the PySide6 application.
- `src/gui/main_window.py` builds the window and handles user interaction.
- `src/game.py` contains the Hangman game state and rules.
- `src/words.py` contains the word lists for each difficulty.
