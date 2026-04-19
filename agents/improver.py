# from gemini_client import generate
from ollama_client import generate

def improver_agent(plan, critique):
    prompt = f"""Improve this study plan based on critique (be concise):

Original Plan:
{plan}

Critique:
{critique}

Generate final improved plan in same format as original."""

    response = generate(prompt)
    return response.strip()