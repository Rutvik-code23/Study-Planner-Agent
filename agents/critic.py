# from gemini_client import generate
from ollama_client import generate

def critic_agent(plan):
    prompt = f"""Critique this study plan (keep response short):

{plan}

List key improvements needed:
- Missing topics
- Weak areas
Be concise."""

    response = generate(prompt)
    return response.strip()