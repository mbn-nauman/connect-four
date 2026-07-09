# Connect Four

A terminal-based Connect Four project written in Python. This README only describes the files currently included in this repository.

The project includes the original two-player version of the game and a newer computer-player version that uses helper functions to choose better moves.

## Features

- Play Connect Four in the terminal
- Choose a custom board size, with a minimum of 4 rows and 4 columns
- Play against another person or against the computer
- Validate non-numeric input, invalid columns, and full columns
- Detect wins horizontally, vertically, and diagonally
- Detect a draw when the board is full
- Use helper functions for basic computer move prediction
- Run doctests for the main board logic

## Project Files

| File | Description |
| --- | --- |
| `connect4_basics_lists.py` | Main game logic for creating the board, printing the board, placing tokens, checking wins, checking draws, and validating input. |
| `connect4_ui_python_basic.py` | Terminal version where two human players play against each other. |
| `connect4_winPrediction.py` | Helper functions used by the computer player to find winning moves, block the player, choose the middle column, and pick open columns. |
| `connect4_computer_ui.py` | Terminal version where Player 1 plays against the computer. |
| `GameDemo.txt` | Sample output showing how the terminal game looks while running. |

## Requirements

- Python 3

No extra packages are required.

## How to Run the Two-Player Game

```bash
python3 connect4_ui_python_basic.py
```

This version asks for the board size and then lets Player 1 and Player 2 take turns entering column numbers.

## How to Play Against the Computer

```bash
python3 connect4_computer_ui.py
```

In this version, Player 1 is the human player and the computer uses token `2`. The computer checks whether it can win, checks whether it needs to block Player 1, and then chooses a reasonable open column.

## How the Computer Chooses a Move

The computer uses the helper functions in `connect4_winPrediction.py` to look at the current board before it places a token. It does not choose randomly first. Instead, it checks the board in this order:

1. It looks for a column where it can place token `2` and win immediately.
2. If it cannot win right away, it checks whether Player 1 has a winning move available and blocks that column.
3. If there is no immediate win or block, it tries to place a token that could set up a future winning move.
4. If none of those moves are found, it tries to play in the middle column because the middle usually gives more possible directions to connect four.
5. If the middle column is full, it chooses the first open column it can find.

To test possible moves, the computer makes a copy of the board, places a token in that copied board, and checks whether that move would create a win. This lets it predict a move without changing the real board until it has chosen the best column.

## How the Game Works

The board is stored as a list of lists. Empty spaces are shown with `_`, Player 1 uses `1`, and Player 2 or the computer uses `2`.

When a player chooses a column, the token drops to the lowest open space in that column. After each move, the program checks for four matching tokens in a row. The game ends when someone wins or when the board is full.

## Running Tests

The core game logic includes doctests. To run them:

```bash
python3 connect4_basics_lists.py
```

If the tests pass, the file prints a success message.

## Notes

- The game is terminal-only.
- The computer player is basic, not unbeatable.
- Column numbers entered by players start at `1`.
- The code is split so the original two-player game still works separately from the computer-player version.
