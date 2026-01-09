# Python Learning Projects

Five hands-on Python projects to build your programming intuition.

---

## Quick Start

**Recommended learning path:**

1. **Project 2** (Daily Journal) - Pure Python basics
2. **Project 3** (Mood Board) - Visual/creative output
3. **Project 1** (Claude Chat) - AI agent with APIs
4. **Project 4** (Data Dashboard) - Data science & visualization

---

## Project 1: Claude Chat Assistant with Tools

**Location:** `01-claude-chat-assistant/`

**What it does:**
- Chat with Claude AI
- Get weather for any city (no API key needed!)
- Random jokes, facts, quotes, and advice
- Shows how AI agents use tools

**Files:**
- `chat_no_weather.py` - Main chat app with working weather
- `test_weather.py` - Debug tool for testing weather APIs
- `run_working.sh` - Run script (handles everything)

**How to run:**
```bash
cd 01-claude-chat-assistant
./run_working.sh
```

**Try these commands:**
```
/help              → See all commands
/weather Tokyo     → Get weather
/joke              → Random joke
/quote             → Inspirational quote
Tell me about AI   → Chat normally with Claude
```

**What you'll learn:**
- API calls with `requests` library
- Error handling (`try/except`)
- Command parsing (detecting `/` commands)
- JSON response handling
- How AI agents use tools
- Virtual environments

---

## Project 2: Daily Journal Generator

**Location:** `02-daily-journal/`

**What it does:**
- Asks 5 questions about your day
- Creates a markdown file with your answers
- Saves as `journal_YYYY-MM-DD.md`

**Files:**
- `journal.py` - The journal app
- `run.sh` - Run script

**How to run:**
```bash
cd 02-daily-journal
./run.sh
```

**What you'll learn:**
- User input with `input()`
- Working with dates (`datetime` module)
- File writing (`with open()`)
- String formatting (f-strings)
- Creating markdown programmatically

**Perfect for beginners** - no external dependencies!

---

## Project 3: Mood Board Generator

**Location:** `03-mood-board-generator/`

**What it does:**
- Choose your mood (energetic, calm, creative, focused, happy)
- Generates colorful ASCII art in your terminal
- Shows inspirational quotes and affirmations
- Each mood has unique colors and patterns

**Files:**
- `mood_board.py` - The mood board generator
- `run.sh` - Run script

**How to run:**
```bash
cd 03-mood-board-generator
./run.sh
```

**What you'll learn:**
- Terminal colors with `colorama`
- ASCII art and visual design
- Layout algorithms (centering, padding, word wrapping)
- Multiple API calls
- Creative coding
- String manipulation

**Most visually impressive!**

---

## Project 4: Personal Data Dashboard (NEW!)

**Location:** `04-data-visualizer/`

**What it does:**
- Generates 30 days of productivity data
- Performs statistical analysis
- Creates 6 beautiful charts (line, bar, scatter, pie, histogram, area)
- Saves CSV data + PNG dashboard

**Files:**
- `analyze.py` - Main analysis script
- `run.sh` - Run script

**How to run:**
```bash
cd 04-data-visualizer
./run.sh
```

**What you'll learn:**
- Pandas DataFrames (data manipulation)
- Matplotlib visualization
- Statistical analysis (mean, correlation, grouping)
- CSV file operations
- Creating professional dashboards

**Perfect for aspiring data scientists!**

---

## Folder Structure

```
python-learning/
├── README.md              ← You are here
├── QUICKSTART.md          ← Virtual environment guide
│
├── 01-claude-chat-assistant/
│   ├── chat_no_weather.py     ← Main app (weather works!)
│   ├── test_weather.py        ← Debug tool
│   ├── run_working.sh         ← Run this!
│   ├── README.md
│   └── venv/                  ← Virtual environment
│
├── 02-daily-journal/
│   ├── journal.py             ← Main app
│   ├── run.sh                 ← Run this!
│   ├── README.md
│   └── venv/
│
├── 03-mood-board-generator/
│   ├── mood_board.py          ← Main app
│   ├── run.sh                 ← Run this!
│   ├── README.md
│   └── venv/
│
└── 04-data-visualizer/
    ├── analyze.py             ← Main app
    ├── run.sh                 ← Run this!
    ├── README.md
    └── venv/
```

---

## Installation & Setup

### First Time Setup (Already Done!)

Virtual environments are already created for each project. Just run the `run.sh` or `run_working.sh` scripts!

### If You Need to Recreate

```bash
cd <project-folder>
python3 -m venv venv
source venv/bin/activate
pip install <packages>
```

See [QUICKSTART.md](QUICKSTART.md) for detailed virtual environment info.

---

## Python Concepts You'll Learn

### Beginner Concepts (Project 2)
- **Variables** - Storing data
- **Functions** - Reusable code blocks
- **User Input** - Getting data from terminal
- **String Formatting** - f-strings like `f"Hello {name}"`
- **File I/O** - Reading and writing files
- **Datetime** - Working with dates and times

### Intermediate Concepts (Projects 1 & 3)
- **API Calls** - Using `requests` library
- **JSON** - Working with API responses
- **Error Handling** - `try/except` blocks
- **Command Parsing** - Detecting special commands
- **Terminal Colors** - Using `colorama`
- **List Comprehensions** - Concise data manipulation

### Data Science Concepts (Project 4)
- **Pandas DataFrames** - Data manipulation and analysis
- **Matplotlib** - Data visualization
- **Statistical Analysis** - Mean, correlation, grouping
- **CSV Operations** - Reading and writing data files
- **NumPy** - Numerical computing

### Advanced Patterns
- **Virtual Environments** - Project isolation
- **State Management** - Conversation history
- **Layout Algorithms** - ASCII art formatting
- **Multiple APIs** - Orchestrating different services

---

## Common Commands

**Run any project:**
```bash
cd <project-folder>
./<run-script>.sh
```

**Activate virtual environment manually:**
```bash
cd <project-folder>
source venv/bin/activate
# Your prompt shows (venv) when active
```

**Deactivate virtual environment:**
```bash
deactivate
```

**Install new packages:**
```bash
source venv/bin/activate
pip install <package-name>
```

---

## Troubleshooting

### Error: "externally managed environment"
→ Use virtual environments! Each project already has one.
→ See [QUICKSTART.md](QUICKSTART.md)

### Error: "Permission denied: ./run.sh"
```bash
chmod +x run.sh
```

### Error: "No such file or directory: venv"
```bash
python3 -m venv venv
```

### Weather not working in Project 1?
→ Use `./run_working.sh` - it uses wttr.in (no API key needed)

### Want to test your OpenWeatherMap API key?
```bash
cd 01-claude-chat-assistant
# Edit test_weather.py and add your API key
python3 test_weather.py
```

---

## Learning Tips

1. **Read the comments** - Each file is heavily commented
2. **Run frequently** - Test after every small change
3. **Break things** - Experiment! Change values, delete lines
4. **Print everything** - Add `print(variable)` to see what's happening
5. **Use Project 1 to learn** - Ask Claude about Python concepts!

### Good Learning Flow

1. **Start with Project 2** - Simplest, pure Python
2. **Read all comments** - Understand each section
3. **Modify something** - Change a question, add a field
4. **Run it again** - See your changes
5. **Move to Project 3** - See visual results
6. **Finally Project 1** - Understand AI agents

---

## Example Session

```bash
# Terminal 1: Try the daily journal
cd 02-daily-journal
./run.sh

# Answer the questions
# Check the generated markdown file

# Terminal 2: Try the mood board
cd 03-mood-board-generator
./run.sh

# Choose mood: 2 (Calm)
# See beautiful colorful output!

# Terminal 3: Try Claude chat
cd 01-claude-chat-assistant
./run_working.sh

# Try commands:
You: /weather London
You: /joke
You: Tell me about Python lists
```

---

## What's Next?

### After These Projects

1. **Combine them** - Make Claude generate journal entries
2. **Add features** - More commands, save chat history
3. **Build your own** - What tool would help YOU?

### Project Ideas

- **Weather Dashboard** - Show 5 cities at once
- **Habit Tracker** - Daily check-ins with streaks
- **Quote of the Day** - Morning inspiration tool
- **Task Manager** - CLI todo list with priorities
- **Pomodoro Timer** - Focus timer with breaks
- **Note Taker** - Quick notes with tags
- **Expense Tracker** - Log and analyze spending

### Libraries to Explore

- **Flask** - Build web apps
- **Streamlit** - Create dashboards
- **Pygame** - Make games
- **Beautiful Soup** - Web scraping
- **Pandas** - Data analysis
- **Click** - Better CLI tools

---

## Resources

**Python Official:**
- [Python Tutorial](https://docs.python.org/3/tutorial/)
- [Python Standard Library](https://docs.python.org/3/library/)

**APIs Used:**
- [Anthropic Claude API](https://docs.anthropic.com/)
- [wttr.in Weather](https://github.com/chubin/wttr.in)
- [JokeAPI](https://official-joke-api.appspot.com/)
- [Quotable API](https://api.quotable.io/)

**Libraries:**
- [Requests](https://requests.readthedocs.io/) - HTTP library
- [Colorama](https://pypi.org/project/colorama/) - Terminal colors

---

## Summary

| Project | Difficulty | Dependencies | Main Concept |
|---------|-----------|--------------|--------------|
| Daily Journal | ⭐ Easy | None | File I/O, datetime |
| Mood Board | ⭐⭐ Medium | colorama, requests | Visual design, APIs |
| Claude Chat | ⭐⭐⭐ Medium | anthropic, requests | AI agents, tools |
| Data Dashboard | ⭐⭐ Medium | pandas, matplotlib, numpy | Data science, visualization |

**Start with what interests you most!**

Each project is self-contained and teaches different Python patterns. All heavily commented for learning.

---

**Ready to start? Pick a project and run it!**

```bash
cd 02-daily-journal && ./run.sh
```

Happy learning! 🐍
