# Project 1: Claude Chat Assistant with Tools

A command-line chat interface with Claude AI plus built-in tools (weather, jokes, facts, quotes).

---

## What This Does

This is an **AI agent with tools** - similar to how ChatGPT or Claude use tools in production:

1. **Chat with Claude** - Normal conversation with AI
2. **Call APIs instantly** - Use commands like `/weather Tokyo`
3. **Multiple data sources** - Weather, jokes, facts, quotes, advice
4. **No API key needed** - Weather uses wttr.in (free, instant)

**This teaches you how modern AI agents work!**

---

## Files in This Project

```
01-claude-chat-assistant/
├── chat_no_weather.py    ← Main app (RECOMMENDED)
├── test_weather.py       ← Debug tool for OpenWeatherMap
├── run_working.sh        ← Run script (use this!)
├── run_simple.sh         ← Alternate run script
├── README.md             ← You are here
└── venv/                 ← Virtual environment
```

---

## How to Run

**Easiest way:**

```bash
cd 01-claude-chat-assistant
./run_working.sh
```

**Manual way (if you want to learn):**

```bash
cd 01-claude-chat-assistant
source venv/bin/activate
pip install anthropic requests
python3 chat_no_weather.py
```

---

## Available Commands

Once running, try these:

```
/help              → Show all commands
/weather <city>    → Get current weather
/joke              → Random joke
/fact              → Random interesting fact
/quote             → Inspirational quote
/advice            → Random advice
/quit              → Exit chat
```

**You can also just chat normally with Claude!**

---

## Example Usage

```
You: /weather Tokyo

Weather in Tokyo, Japan:
🌡️  Temperature: 12°C (feels like 10°C)
☁️  Conditions: Partly cloudy
💧 Humidity: 55%
💨 Wind: 15 km/h

(Powered by wttr.in - no API key needed!)

───────────────────────────────────────

You: /joke

😄 Why don't scientists trust atoms?
   Because they make up everything!

───────────────────────────────────────

You: Tell me about Python lists

Claude: Python lists are ordered, mutable collections...
[Full AI response]
```

---

## What You'll Learn

### Core Python Concepts

**1. API Calls**
```python
response = requests.get(url, params=params)
data = response.json()
```

**2. Error Handling**
```python
try:
    result = api_call()
except Exception as e:
    print(f"Error: {e}")
```

**3. Command Parsing**
```python
if user_input.startswith("/weather "):
    city = user_input[9:]  # Everything after "/weather "
    get_weather(city)
```

**4. String Slicing**
```python
"/weather Tokyo"[9:]  # Returns "Tokyo"
```

**5. Conversation State**
```python
conversation_history = []
conversation_history.append({
    "role": "user",
    "content": message
})
```

---

## APIs Used

| API | Purpose | API Key? | Cost |
|-----|---------|----------|------|
| **Claude (Anthropic)** | AI chat | ✅ Yes | Pay per use |
| **wttr.in** | Weather | ❌ No | Free |
| **JokeAPI** | Jokes | ❌ No | Free |
| **Quotable** | Quotes | ❌ No | Free |
| **Advice Slip** | Advice | ❌ No | Free |

---

## Experiments to Try

### Easy Modifications

1. **Add a new command** - Pick any free API
2. **Change the system prompt** - Make Claude formal/casual/technical
3. **Add emoji reactions** - Detect mood and add emojis

### Medium Challenges

4. **Save conversation history** - Write to file, load on startup
5. **Add command aliases** - `/w` instead of `/weather`
6. **Multi-city weather** - Show multiple cities at once

---

## Troubleshooting

**"ModuleNotFoundError"**
```bash
source venv/bin/activate
pip install anthropic requests
```

**Weather not working?**
→ wttr.in might be slow, try again
→ Or use OpenWeatherMap (see test_weather.py)

---

**You're building a real AI agent!** This is the same pattern used in production systems.

Start simple, experiment, break things, learn! 🚀
