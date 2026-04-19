# from gemini_client import generate
from ollama_client import generate

def planner_agent(topic):
    prompt = f"""Break "{topic}" into 5-7 key subtopics for learning.
Format as bullet points only. Be concise."""

    response = generate(prompt)
    return response.strip()