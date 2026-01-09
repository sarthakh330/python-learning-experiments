#!/usr/bin/env python3
"""
Weather API Debugger
Run this to see exactly what's wrong with the weather API
"""

import requests
import json

# Put your actual API key here
WEATHER_API_KEY = "YOUR_API_KEY_HERE"  # Replace this!

print("=" * 60)
print("WEATHER API DEBUGGER")
print("=" * 60)

# Test city
city = "London"

print(f"\nTesting weather API for: {city}")
print(f"API Key: {WEATHER_API_KEY[:10]}... (first 10 chars)")

# Make the API call
url = "http://api.openweathermap.org/data/2.5/weather"
params = {
    "q": city,
    "appid": WEATHER_API_KEY,
    "units": "metric"
}

print(f"\nFull URL: {url}")
print(f"Parameters: {params}")
print("\nMaking API call...\n")

try:
    response = requests.get(url, params=params, timeout=10)

    print(f"Status Code: {response.status_code}")
    print(f"Response Headers: {dict(response.headers)}")
    print("\nFull Response:")
    print("-" * 60)

    # Pretty print the JSON
    try:
        data = response.json()
        print(json.dumps(data, indent=2))
    except:
        print(response.text)

    print("-" * 60)

    # Analyze the response
    if response.status_code == 200:
        data = response.json()
        print("\n✅ SUCCESS! API is working!")
        print(f"\nWeather in {city}:")
        print(f"  Temperature: {data['main']['temp']}°C")
        print(f"  Conditions: {data['weather'][0]['description']}")
        print(f"  Humidity: {data['main']['humidity']}%")

    elif response.status_code == 401:
        print("\n❌ ERROR: Invalid API Key")
        print("   - Check if you copied the key correctly")
        print("   - New keys take 10 minutes to 2 hours to activate")
        print("   - Make sure you're using the 'API key' not 'App ID'")

    elif response.status_code == 404:
        print("\n❌ ERROR: City not found")
        print("   - Try a different city name")

    else:
        print(f"\n❌ ERROR: Unexpected status code {response.status_code}")

except Exception as e:
    print(f"\n❌ EXCEPTION: {str(e)}")
    print("   - Check your internet connection")
    print("   - The API might be down")

print("\n" + "=" * 60)
print("COMMON ISSUES:")
print("=" * 60)
print("""
1. NEW API KEY NOT ACTIVATED YET
   → Wait 10-120 minutes after signup
   → Check: https://home.openweathermap.org/api_keys

2. WRONG API KEY FORMAT
   → Should be 32 characters long
   → Example: a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6

3. FREE TIER LIMITATIONS
   → 60 calls per minute
   → 1,000,000 calls per month
   → Current weather only (no forecasts)

4. NEED TO ACTIVATE API KEY
   → Go to: https://home.openweathermap.org/api_keys
   → Make sure your key shows "Active" status
""")
