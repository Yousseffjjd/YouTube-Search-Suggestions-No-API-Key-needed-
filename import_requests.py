import requests
import json

def get_youtube_suggestions(keyword):
    url = "https://suggestqueries.google.com/complete/search"
    params = {
        "client": "firefox",   # ← Changed! "firefox" returns real JSON
        "q": keyword,
        "ds": "yt"
    }

    response = requests.get(url, params=params)

    # Check if we got a valid response
    print("Status code:", response.status_code)
    print("Raw response:", response.text[:200])  # Show first 200 chars

    suggestions = response.json()  # Parse JSON
    return suggestions[1]          # List of suggestions


# Test it
results = get_youtube_suggestions("how to cook")

print("\n--- YouTube Suggestions ---")
for i, suggestion in enumerate(results, 1):
    print(f"{i}. {suggestion}")