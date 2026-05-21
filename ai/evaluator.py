import requests

from config import OLLAMA_HOST, MODEL_NAME

OLLAMA_URL = f"{OLLAMA_HOST}/api/generate"


def evaluate_candidate(questions_answers):

    prompt = f"""
You are a senior technical interviewer.

Analyze candidate answers.

Generate:

1. Overall Score /100
2. Strengths
3. Weaknesses
4. Technical Level
5. Detailed Feedback
6. Hiring Recommendation

Questions and Answers:

{questions_answers}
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

    return result["response"]