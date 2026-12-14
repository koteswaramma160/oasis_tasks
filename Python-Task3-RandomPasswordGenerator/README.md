# Random Password Generator

A Tkinter desktop app that generates passwords using Python's cryptographically secure `secrets` module.

## Features
- Choose a password length from 8 to 64 characters
- Select uppercase, lowercase, numbers, and symbols
- Requires at least two character types
- Option to allow or exclude ambiguous characters (`0`, `O`, `1`, `l`, `I`)
- Guarantees at least one character from each selected type
- Strength label based on length and character diversity
- Copy password to clipboard
- Shows the last five generated passwords in the current session only
- Does not write passwords to a file

## Requirements
- Python 3.9 or newer
- Tkinter (included with most standard Python installations)

## Run
```bash
python main.py
```

## Security note
The app uses `secrets`, not the predictable `random` module. Password history is held in memory only and disappears when the application closes. Clipboard contents may remain available to other applications, so avoid copying passwords on shared devices.
