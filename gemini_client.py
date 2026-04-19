import requests
import os

api_key = os.environ.get("GEMINI_API_KEY")

URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"

def generate(prompt):
    headers = {"Content-Type": "application/json"}

    data = {
        "contents": [
            {"parts": [{"text": prompt}]}
        ]
    }

    response = requests.post(URL, headers=headers, json=data)

    result = response.json()

    try:
        text = result["candidates"][0]["content"]["parts"][0]["text"].strip()
        return text
    except:
        print("Error:", result)
        return "Error generating response"