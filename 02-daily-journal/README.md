# Project 2: Daily Journal Generator

A fun command-line tool that asks about your day and saves it as a beautiful markdown file.

## What This Does

This program:
1. Asks you 5 questions about your day
2. Formats your answers into a nice markdown document
3. Saves it with today's date as the filename
4. Creates a file you can open in any text editor

## What You'll Learn

- **Datetime**: Working with dates and times in Python
- **String Formatting**: Using f-strings to create text
- **File I/O**: Writing data to files
- **User Input**: Getting answers from users
- **Markdown**: Creating formatted documents programmatically

## How to Run

```bash
# No installation needed - uses Python's built-in libraries!

# Run the journal program
python3 journal.py
```

## Example Output

The program will create a file like `journal_2026-01-08.md`:

```markdown
# Daily Journal Entry

**Date:** January 08, 2026
**Time:** 02:30 PM

---

## Mood Score
8/10

## Highlight of the Day
Had a great brainstorming session about agent primitives

## What I Learned
Python's datetime module is really powerful

## Gratitude
My curiosity and learning mindset

## Tomorrow's Goal
Build another Python project

---

*Generated with Python Daily Journal*
```

## Key Python Concepts

### 1. Datetime Module
```python
from datetime import datetime
today = datetime.now()
date_str = today.strftime("%B %d, %Y")  # January 08, 2026
```

### 2. Multi-line Strings (with f-strings)
```python
content = f"""
# Title
{variable_here}
"""
```

### 3. File Writing
```python
with open(filename, 'w') as file:
    file.write(content)
```

### 4. String Formatting
```python
filename = f"journal_{today.strftime('%Y-%m-%d')}.md"
```

## Try These Experiments

1. Run it multiple times in one day - see how it handles existing files
2. Add more questions to customize your journal
3. Change the markdown format to add emojis or sections
4. Create a "read past entries" feature
5. Add categories (work, personal, learning, etc.)

## Next Steps

- Add a feature to read past journal entries
- Create a weekly summary that combines all entries
- Add mood tracking over time (graph your mood scores)
- Export to different formats (HTML, PDF)
- Add prompts that change based on day of week
