# Desktop Pet 🐱

A tiny pixel cat that walks across your screen and keeps it from going to sleep.

## Features

- Pixel art cat walks across the bottom of your screen
- Prevents screen from going to sleep using `caffeinate`
- Transparent background — cat floats directly on your desktop
- Semi-transparent so it stays out of the way
- Press `Esc` or right-click to quit the cat

## Requirements

- macOS
- Python (Anaconda recommended)
- tkinter (built-in with Python)

## Setup

Install dependencies:
\`\`\`bash
conda install -c conda-forge pygame
\`\`\`

## Usage

**Start screen guard (no cat):**
\`\`\`bash
./pet.sh start
\`\`\`

**Start pixel cat (also prevents sleep):**
\`\`\`bash
/opt/anaconda3/bin/python cat_pet.py
\`\`\`

**Stop screen guard:**
\`\`\`bash
./pet.sh stop
\`\`\`

**Check status:**
\`\`\`bash
./pet.sh status
\`\`\`

**Kill all cats:**
\`\`\`bash
pkill -f cat_pet.py
\`\`\`

## Files

| File | Description |
|------|-------------|
| `pet.sh` | Shell script to control screen guard |
| `cat_pet.py` | Pixel cat desktop pet |
| `README.md` | This file |

## Notes

- The cat runs independently from the screen guard
- Running `cat_pet.py` multiple times spawns multiple cats
- Adjust transparency by changing `-alpha` value (0.0–1.0) in `cat_pet.py`
- Adjust speed by changing `speed = 3` in `cat_pet.py`
