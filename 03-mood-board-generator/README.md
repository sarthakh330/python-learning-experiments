# Project 3: Daily Mood Board Generator

Creates a beautiful, colorful terminal art display with quotes, affirmations, and patterns!

## What This Does

This is a **visual/creative** Python app:
1. Asks for your current mood
2. Generates a colorful ASCII art board
3. Shows inspirational quotes based on your mood
4. Displays affirmations and patterns
5. Saves to a file for later

**This is what it looks like:**
```
╔══════════════════════════════════════════════════════════════╗
║                    DAILY MOOD BOARD                          ║
║                                                              ║
║                  Wednesday, January 08, 2026                 ║
║                         02:30 PM                             ║
║                                                              ║
║  Current Mood:                  CALM                         ║
╚══════════════════════════════════════════════════════════════╝

    ～～～～～～～～～～～～～～～
    ～ ～ ～ ～ ～ ～ ～ ～ ～ ～ ～
    ～～～～～～～～～～～～～～～

┌────────────────────────────────────────────────────────────┐
│                                                            │
│  The present moment is filled with joy and happiness.      │
│                                                            │
│  — Thich Nhat Hanh                                         │
└────────────────────────────────────────────────────────────┘

╭────────────────────────────────────────────────────────────╮
│                                                            │
│               I choose to be happy                         │
│                                                            │
╰────────────────────────────────────────────────────────────╯
```

**...but in FULL COLOR!** (cyan, magenta, yellow, etc.)

## What You'll Learn

- **Terminal Colors**: Using colorama to make beautiful displays
- **ASCII Art**: Creating visual patterns with text
- **Layout Design**: Building boxes and formatting text
- **String Manipulation**: Word wrapping, centering, padding
- **Multiple APIs**: Fetching quotes from web services
- **Visual Thinking**: How to design in code

## How to Run

```bash
# 1. Install colorama for colors
pip3 install colorama requests

# 2. Run the mood board generator
python3 mood_board.py

# 3. Choose your mood (1-5)
# 4. See your beautiful mood board!
```

## Mood Types

1. **Energetic** ⚡ - Yellow lightning bolts
2. **Calm** 🌊 - Cyan waves
3. **Creative** ✨ - Magenta stars
4. **Focused** 🎯 - Blue lines
5. **Happy** ☀️ - Green suns

Each mood has:
- Different color scheme
- Different ASCII pattern
- Matching affirmations
- Unique vibe

## Key Python Concepts

### 1. Terminal Colors
```python
from colorama import Fore, Style

print(Fore.CYAN + "This is cyan!")
print(Fore.YELLOW + Style.BRIGHT + "This is bright yellow!")
```

### 2. ASCII Art in Variables
```python
PATTERN = """
⚡ ⚡ ⚡ ⚡
⚡ ⚡ ⚡ ⚡
"""
```

### 3. String Formatting and Centering
```python
text = "Hello"
centered = f"{text:^60}"  # Center in 60 chars
padded = text.ljust(60)   # Left-align with padding
```

### 4. Dictionaries for Mapping
```python
MOOD_COLORS = {
    "energetic": Fore.YELLOW,
    "calm": Fore.CYAN
}
```

### 5. Word Wrapping Algorithm
```python
for word in words:
    if len(current_line + word) < 50:
        current_line += word + " "
    else:
        lines.append(current_line)
        current_line = word + " "
```

## Try These Experiments

1. **Add more moods** - Create "Anxious", "Motivated", "Grateful"
2. **Add weather** - Integrate weather API to show conditions
3. **Daily goals** - Add a section for today's goal
4. **Animations** - Make patterns animate (advanced)
5. **Custom patterns** - Design your own ASCII art
6. **Color gradients** - Mix colors for effects
7. **Export to HTML** - Save with colors as HTML

## Design Thinking

This project teaches you how to:
- Think visually in code
- Build layouts with characters
- Use color for emotion
- Create user delight
- Balance form and function

## Creative Additions

Add these sections to your mood board:
- Today's goal
- Weather forecast
- Random zen koan
- Emoji mood tracker
- Color palette display
- Habit tracker
- Gratitude section

## Next Steps

- Build a weekly mood tracker
- Create different themes (minimalist, maximalist, retro)
- Add animations with time.sleep()
- Make it responsive to terminal size
- Build a GUI version with tkinter
- Generate shareable images

## Why This Matters

This project shows you that code isn't just logic - it's **creative**! You can build beautiful, delightful experiences with just text and colors. This is the foundation for:
- CLI tools that feel great to use
- Terminal dashboards
- Developer tools with personality
- Creative coding and generative art
