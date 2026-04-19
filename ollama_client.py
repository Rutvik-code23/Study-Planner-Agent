import requests

def generate(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "gemma3:4b",
                "prompt": prompt,
                "stream": False
            }
        )

        data = response.json()

        if "response" not in data:
            print("❌ Error:", data)
            return "LLM error"

        # Clean up response - remove excessive whitespace and trim
        text = data["response"].strip()
        return text

    except Exception as e:
        print("❌ Connection error:", e)
        return "Ollama not running"