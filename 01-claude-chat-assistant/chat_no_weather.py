#!/usr/bin/env python3
"""
PROJECT 1: Claude Chat Assistant (Alternative Weather - No API Key!)
Uses a free weather service that doesn't require signup

WHAT YOU'LL LEARN:
- Making API calls to Claude
- Calling multiple APIs
- Handling JSON responses
- Error handling with try/except
- Building tool-enabled agents
"""

import requests
from anthropic import Anthropic

# API Key (only need Claude API key!)
# Replace with your actual API key from https://console.anthropic.com/settings/keys
CLAUDE_API_KEY = "your-api-key-here"  # Get from Anthropic Console

# Initialize Claude client
client = Anthropic(api_key=CLAUDE_API_KEY)

# Conversation history
conversation_history = []

# =============================================================================
# TOOL FUNCTIONS
# =============================================================================

def get_weather(city):
    """
    Get weather using wttr.in (no API key needed!)
    This is a free service that works immediately
    """
    try:
        # wttr.in provides weather without API keys!
        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            data = response.json()

            # Extract current conditions
            current = data['current_condition'][0]
            temp_c = current['temp_C']
            feels_like = current['FeelsLikeC']
            description = current['weatherDesc'][0]['value']
            humidity = current['humidity']
            wind_speed = current['windspeedKmph']

            # Get location info
            location = data['nearest_area'][0]
            area_name = location['areaName'][0]['value']
            country = location['country'][0]['value']

            return f"""
Weather in {area_name}, {country}:
🌡️  Temperature: {temp_c}°C (feels like {feels_like}°C)
☁️  Conditions: {description}
💧 Humidity: {humidity}%
💨 Wind: {wind_speed} km/h

(Powered by wttr.in - no API key needed!)
"""
        else:
            return f"Sorry, couldn't find weather for {city}"

    except Exception as e:
        return f"Weather error: {str(e)}\nTry: /weather London or /weather Tokyo"

def get_random_joke():
    """Get a random joke"""
    try:
        url = "https://official-joke-api.appspot.com/random_joke"
        response = requests.get(url, timeout=5)
        data = response.json()
        return f"😄 {data['setup']}\n   {data['punchline']}"
    except Exception as e:
        return f"Joke API error: {str(e)}"

def get_random_fact():
    """Get a random fact"""
    try:
        url = "https://uselessfacts.jsph.pl/random.json?language=en"
        response = requests.get(url, timeout=5)
        data = response.json()
        return f"💡 {data['text']}"
    except Exception as e:
        return f"Fact API error: {str(e)}"

def get_advice():
    """Get random advice"""
    try:
        url = "https://api.adviceslip.com/advice"
        response = requests.get(url, timeout=5)
        data = response.json()
        return f"💭 {data['slip']['advice']}"
    except Exception as e:
        return f"Advice API error: {str(e)}"

def get_quote():
    """Get an inspirational quote"""
    try:
        url = "https://api.quotable.io/random"
        response = requests.get(url, timeout=5)
        data = response.json()
        return f"✨ \"{data['content']}\"\n   — {data['author']}"
    except Exception as e:
        return f"Quote API error: {str(e)}"

# =============================================================================
# COMMAND HANDLER
# =============================================================================

def handle_special_commands(user_input):
    """
    Check if user typed a special command
    """
    input_lower = user_input.lower()

    # Weather command: /weather <city>
    if input_lower.startswith("/weather "):
        city = user_input[9:].strip()
        return True, get_weather(city)

    # Joke command
    if input_lower in ["/joke", "/tell me a joke"]:
        return True, get_random_joke()

    # Fact command
    if input_lower in ["/fact", "/random fact"]:
        return True, get_random_fact()

    # Advice command
    if input_lower in ["/advice", "/give me advice"]:
        return True, get_advice()

    # Quote command
    if input_lower in ["/quote", "/inspire me"]:
        return True, get_quote()

    # Help command
    if input_lower in ["/help", "/commands"]:
        help_text = """
Available Commands:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
/weather <city>  → Get current weather (NO API KEY!)
/joke           → Random joke
/fact           → Random interesting fact
/advice         → Random advice
/quote          → Inspirational quote
/help           → Show this help
/quit           → Exit chat
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

You can also just chat normally with Claude!

Examples:
  /weather Tokyo
  /weather San Francisco
  /weather London
"""
        return True, help_text

    return False, None

# =============================================================================
# CLAUDE CHAT
# =============================================================================

def chat_with_claude(user_message):
    """Send message to Claude and get response"""
    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    response = client.messages.create(
        model="claude-sonnet-4-5-20250929",
        max_tokens=1024,
        messages=conversation_history,
        system="You are a helpful assistant. Keep responses concise and friendly. When users mention weather/jokes/facts, remind them they can use commands like /weather <city>, /joke, /fact, /advice, or /quote for instant results!"
    )

    assistant_message = response.content[0].text

    conversation_history.append({
        "role": "assistant",
        "content": assistant_message
    })

    return assistant_message

# =============================================================================
# MAIN PROGRAM
# =============================================================================

def main():
    """Main chat loop"""
    print("=" * 60)
    print("🤖 CLAUDE CHAT ASSISTANT (with Working Weather!)")
    print("=" * 60)
    print("\nUsing wttr.in for weather - NO API KEY NEEDED!")
    print("Type /help to see available commands")
    print("Type normally to chat with Claude")
    print("Type 'quit' to exit\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ['quit', 'exit', 'bye', '/quit']:
            print("\n👋 Goodbye!")
            break

        if not user_input:
            continue

        is_command, command_result = handle_special_commands(user_input)

        if is_command:
            print(f"\n{command_result}\n")
        else:
            print("\nClaude: ", end="")
            response = chat_with_claude(user_input)
            print(response + "\n")

if __name__ == "__main__":
    main()
