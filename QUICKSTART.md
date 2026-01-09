# Quick Start Guide (macOS)

You're getting the "externally managed environment" error. This is normal on macOS!

## The Problem

Modern Python (especially via Homebrew) blocks global package installation to protect your system.

## The Solution

I've set up **virtual environments** for each project. This is the CORRECT way to do Python development!

---

## How to Run Each Project

### Project 1: Claude Chat Assistant

```bash
cd 01-claude-chat-assistant
./run.sh
```

That's it! The script handles everything.

**Or manually:**
```bash
cd 01-claude-chat-assistant
source venv/bin/activate
pip install anthropic requests
python3 chat.py
```

---

### Project 2: Daily Journal

```bash
cd 02-daily-journal
./run.sh
```

**Or manually:**
```bash
cd 02-daily-journal
python3 journal.py  # No dependencies needed!
```

---

### Project 3: Mood Board Generator

```bash
cd 03-mood-board-generator
./run.sh
```

**Or manually:**
```bash
cd 03-mood-board-generator
source venv/bin/activate
pip install colorama requests
python3 mood_board.py
```

---

## What's a Virtual Environment?

Think of it like a separate Python sandbox for each project:

- **System Python** → Your Mac's Python (protected, don't touch!)
- **Virtual Environment** → Your project's Python (safe to install packages)

**Key commands:**
```bash
# Create a venv (already done for you!)
python3 -m venv venv

# Activate it (do this before pip install)
source venv/bin/activate

# Your prompt will change to show (venv)
(venv) You:

# Deactivate when done
deactivate
```

---

## Why This Matters

**Bad approach (what you tried):**
```bash
pip3 install anthropic  # ❌ Breaks system Python
```

**Good approach (what we're doing now):**
```bash
source venv/bin/activate
pip install anthropic  # ✅ Installs only in this project
```

---

## Troubleshooting

**Error: "No such file or directory: venv/bin/activate"**
→ Run this first: `python3 -m venv venv`

**Error: "Permission denied: ./run.sh"**
→ Run this first: `chmod +x run.sh`

**Want to start fresh?**
```bash
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install <packages>
```

---

## Pro Tips

1. **Always activate venv before coding:**
   ```bash
   source venv/bin/activate
   ```

2. **Check if venv is active:**
   Your prompt should show `(venv)`

3. **Deactivate when done:**
   ```bash
   deactivate
   ```

4. **Use the run.sh scripts - they handle everything!**

---

## What You're Learning

This isn't just fixing an error - you're learning **proper Python development**:

- Virtual environments (industry standard)
- Dependency isolation
- Project organization
- Shell scripting

Every Python developer uses virtual environments. You're already doing it right!

---

**Now try running a project:**
```bash
cd 01-claude-chat-assistant
./run.sh
```
