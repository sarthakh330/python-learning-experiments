#!/usr/bin/env python3
"""
PROJECT 2: Daily Journal Generator
A fun tool that asks about your day and saves it to a markdown file

WHAT YOU'LL LEARN:
- Working with dates and times
- User input and string formatting
- File operations (reading/writing)
- Creating markdown files
- Using Python's datetime module
"""

from datetime import datetime
import os

def ask_question(question):
    """
    Ask a question and get user's answer
    Simple but powerful - this is how ALL user input works in Python!
    """
    print(f"\n{question}")
    answer = input("> ").strip()
    return answer

def get_journal_filename():
    """
    Create a filename based on today's date
    Example: journal_2026-01-08.md
    """
    today = datetime.now()
    # Format: journal_YYYY-MM-DD.md
    filename = f"journal_{today.strftime('%Y-%m-%d')}.md"
    return filename

def create_journal_entry():
    """
    Ask questions and build the journal entry
    Returns a formatted markdown string
    """

    # Get today's date in readable format
    today = datetime.now()
    date_str = today.strftime("%B %d, %Y")  # Example: January 08, 2026
    time_str = today.strftime("%I:%M %p")   # Example: 02:30 PM

    print("=" * 60)
    print("DAILY JOURNAL")
    print("=" * 60)
    print(f"\nDate: {date_str}")
    print(f"Time: {time_str}\n")
    print("Answer a few questions about your day...")

    # Ask questions
    mood = ask_question("1. How are you feeling today? (1-10)")
    highlight = ask_question("2. What was the highlight of your day?")
    learned = ask_question("3. What did you learn today?")
    grateful = ask_question("4. What are you grateful for?")
    tomorrow = ask_question("5. What's one thing you want to do tomorrow?")

    # Build the markdown content
    # This uses triple quotes for multi-line strings
    # The f before the quote means we can insert variables with {variable}
    journal_content = f"""# Daily Journal Entry

**Date:** {date_str}
**Time:** {time_str}

---

## Mood Score
{mood}/10

## Highlight of the Day
{highlight}

## What I Learned
{learned}

## Gratitude
{grateful}

## Tomorrow's Goal
{tomorrow}

---

*Generated with Python Daily Journal*
"""

    return journal_content

def save_journal(content, filename):
    """
    Save the journal entry to a file

    HOW FILE WRITING WORKS:
    1. Open a file (create if doesn't exist)
    2. Write content to it
    3. Close the file (automatically done with 'with')
    """

    with open(filename, 'w') as file:
        file.write(content)

    print(f"\n✅ Journal saved to: {filename}")

def main():
    """
    Main function that runs the journal program
    """

    # Create the journal entry
    journal_content = create_journal_entry()

    # Get filename
    filename = get_journal_filename()

    # Show preview
    print("\n" + "=" * 60)
    print("PREVIEW")
    print("=" * 60)
    print(journal_content)

    # Ask if user wants to save
    print("=" * 60)
    save_choice = input("\nSave this journal entry? (yes/no): ").strip().lower()

    if save_choice in ['yes', 'y']:
        save_journal(journal_content, filename)
        print(f"\n💡 TIP: Open '{filename}' in any text editor to read it!")
    else:
        print("\nJournal not saved.")

# Run the program
if __name__ == "__main__":
    main()
