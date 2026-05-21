import requests

from config import OLLAMA_HOST, MODEL_NAME

OLLAMA_URL = f"{OLLAMA_HOST}/api/generate"


def generate_quiz(skills):

    prompt = f"""
Generate exactly 10 technical interview questions.

Skills:
{skills}

RULES:
- Return only questions
- One question per line
- No answers
- No markdown
- Format:
1. Question...
2. Question...
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload
    )

    result = response.json()

    text = result["response"]

    questions = []

    for line in text.split("\n"):

        line = line.strip()

        if "." in line:

            parts = line.split(".", 1)

            if parts[0].isdigit():

                question = parts[1].strip()

                questions.append(question)

    return questions[:10]