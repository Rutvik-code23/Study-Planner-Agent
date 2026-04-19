# from gemini_client import generate
from ollama_client import generate

def scheduler_agent(subtopics):
    prompt = f"""Create a concise 7-day study schedule:

{subtopics}

Format: Day X: [topic] (time estimate). Be brief and practical."""

    response = generate(prompt)
    return response.strip()