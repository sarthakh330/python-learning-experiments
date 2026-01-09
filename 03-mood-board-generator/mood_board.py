#!/usr/bin/env python3
"""
PROJECT 3: Daily Mood Board Generator
Creates a beautiful, colorful terminal art board with quotes, weather, and art

WHAT YOU'LL LEARN:
- Terminal colors and styling (colorama)
- ASCII art generation
- Multiple API calls
- Layout and design in code
- Random selection and creativity
"""

import requests
import random
from datetime import datetime
from colorama import Fore, Back, Style, init

# Initialize colorama for colored terminal output
init(autoreset=True)

# =============================================================================
# ASCII ART PATTERNS - Different moods have different patterns
# =============================================================================

MOOD_PATTERNS = {
    "energetic": """
    ⚡ ⚡ ⚡ ⚡ ⚡ ⚡ ⚡ ⚡
    ⚡ ⚡ ⚡ ⚡ ⚡ ⚡ ⚡ ⚡
    ⚡ ⚡ ⚡ ⚡ ⚡ ⚡ ⚡ ⚡
    """,

    "calm": """
    ～～～～～～～～～～～～～～～
    ～ ～ ～ ～ ～ ～ ～ ～ ～ ～ ～
    ～～～～～～～～～～～～～～～
    """,

    "creative": """
    ✨ ⭐ ✨ ⭐ ✨ ⭐ ✨ ⭐
    ⭐ ✨ ⭐ ✨ ⭐ ✨ ⭐ ✨
    ✨ ⭐ ✨ ⭐ ✨ ⭐ ✨ ⭐
    """,

    "focused": """
    ━━━━━━━━━━━━━━━━━━━━━━━━
    ━━━━━━━━━━━━━━━━━━━━━━━━
    ━━━━━━━━━━━━━━━━━━━━━━━━
    """,

    "happy": """
    ☀️  ☀️  ☀️  ☀️  ☀️  ☀️  ☀️
    ☀️  ☀️  ☀️  ☀️  ☀️  ☀️  ☀️
    ☀️  ☀️  ☀️  ☀️  ☀️  ☀️  ☀️
    """
}

# Color schemes for different moods
MOOD_COLORS = {
    "energetic": Fore.YELLOW,
    "calm": Fore.CYAN,
    "creative": Fore.MAGENTA,
    "focused": Fore.BLUE,
    "happy": Fore.GREEN
}

# =============================================================================
# API FUNCTIONS - Fetch inspiring content
# =============================================================================

def get_inspirational_quote():
    """
    Get a random inspirational quote
    """
    try:
        url = "https://api.quotable.io/random?tags=inspirational"
        response = requests.get(url, timeout=5)
        data = response.json()

        return {
            "quote": data['content'],
            "author": data['author']
        }
    except:
        return {
            "quote": "The best time to start was yesterday. The next best time is now.",
            "author": "Unknown"
        }

def get_zen_quote():
    """
    Get a zen/mindfulness quote
    """
    zen_quotes = [
        ("Be present in all things and thankful for all things.", "Maya Angelou"),
        ("The present moment is filled with joy and happiness.", "Thich Nhat Hanh"),
        ("Simplicity is the ultimate sophistication.", "Leonardo da Vinci"),
        ("Life is really simple, but we insist on making it complicated.", "Confucius"),
        ("The obstacle is the path.", "Zen Proverb")
    ]

    quote, author = random.choice(zen_quotes)
    return {"quote": quote, "author": author}

def get_affirmation():
    """
    Get a daily affirmation
    """
    affirmations = [
        "I am capable of amazing things",
        "Today is full of possibilities",
        "I choose to be happy",
        "I am exactly where I need to be",
        "My potential is limitless",
        "I embrace the journey",
        "I am growing every day",
        "I trust the process"
    ]

    return random.choice(affirmations)

# =============================================================================
# VISUAL COMPONENTS - Build the mood board
# =============================================================================

def create_header(mood, color):
    """
    Create a colorful header with date and mood
    """
    today = datetime.now()
    date_str = today.strftime("%A, %B %d, %Y")
    time_str = today.strftime("%I:%M %p")

    header = f"""
╔══════════════════════════════════════════════════════════════╗
║                    DAILY MOOD BOARD                          ║
║                                                              ║
║  {date_str:^60}  ║
║  {time_str:^60}  ║
║                                                              ║
║  Current Mood: {mood.upper():^44}  ║
╚══════════════════════════════════════════════════════════════╝
"""

    return color + header

def create_quote_box(quote_data, color):
    """
    Create a beautiful quote box
    """
    quote = quote_data['quote']
    author = quote_data['author']

    # Word wrap the quote to 50 characters
    words = quote.split()
    lines = []
    current_line = ""

    for word in words:
        if len(current_line + word) < 50:
            current_line += word + " "
        else:
            lines.append(current_line.strip())
            current_line = word + " "

    if current_line:
        lines.append(current_line.strip())

    # Build the box
    box = "\n" + color + "┌" + "─" * 60 + "┐\n"
    box += color + "│" + " " * 60 + "│\n"

    for line in lines:
        box += color + "│  " + Style.BRIGHT + line.ljust(56) + Style.NORMAL + color + "  │\n"

    box += color + "│" + " " * 60 + "│\n"
    box += color + "│" + f"  — {author}".ljust(58) + "  │\n"
    box += color + "└" + "─" * 60 + "┘\n"

    return box

def create_affirmation_box(affirmation, color):
    """
    Create an affirmation box
    """
    box = "\n" + color + "╭" + "─" * 60 + "╮\n"
    box += color + "│" + " " * 60 + "│\n"
    box += color + "│" + f"{affirmation:^60}" + "│\n"
    box += color + "│" + " " * 60 + "│\n"
    box += color + "╰" + "─" * 60 + "╯\n"

    return Style.BRIGHT + box

def create_pattern_box(pattern, color):
    """
    Display the mood pattern
    """
    return "\n" + color + pattern + Style.RESET_ALL

# =============================================================================
# MAIN PROGRAM
# =============================================================================

def main():
    """
    Generate and display the mood board
    """

    print(Fore.CYAN + Style.BRIGHT + "\n✨ MOOD BOARD GENERATOR ✨\n")

    # Ask for mood
    print("What's your current mood?\n")
    print("1. Energetic ⚡")
    print("2. Calm 🌊")
    print("3. Creative ✨")
    print("4. Focused 🎯")
    print("5. Happy ☀️")

    mood_choice = input("\nChoose (1-5): ").strip()

    # Map choice to mood
    mood_map = {
        "1": "energetic",
        "2": "calm",
        "3": "creative",
        "4": "focused",
        "5": "happy"
    }

    mood = mood_map.get(mood_choice, "calm")
    color = MOOD_COLORS[mood]
    pattern = MOOD_PATTERNS[mood]

    # Clear screen (optional - comment out if you don't want this)
    print("\n" * 2)

    # Generate content
    print(color + "Generating your mood board...\n")

    quote_data = get_inspirational_quote()
    affirmation = get_affirmation()

    # Build and display the board
    print(create_header(mood, color))
    print(create_pattern_box(pattern, color))
    print(create_quote_box(quote_data, color))
    print(create_affirmation_box(affirmation, color))
    print(create_pattern_box(pattern, color))

    # Footer
    footer = f"\n{color}{'═' * 62}\n"
    footer += f"{Fore.WHITE}Take a screenshot or save this as inspiration for your day!\n"
    footer += f"{color}{'═' * 62}\n"

    print(footer)

    # Ask to save
    save_choice = input("\n💾 Save this mood board? (yes/no): ").strip().lower()

    if save_choice in ['yes', 'y']:
        filename = f"mood_board_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

        # Create text version (without colors)
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"DAILY MOOD BOARD\n")
            f.write(f"Date: {datetime.now().strftime('%A, %B %d, %Y %I:%M %p')}\n")
            f.write(f"Mood: {mood.upper()}\n\n")
            f.write(f"Quote: {quote_data['quote']}\n")
            f.write(f"Author: {quote_data['author']}\n\n")
            f.write(f"Affirmation: {affirmation}\n\n")
            f.write(pattern)

        print(f"\n✅ Saved to {filename}")

if __name__ == "__main__":
    main()
