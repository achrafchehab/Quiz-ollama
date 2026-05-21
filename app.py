from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

from db.queries import get_candidate_by_id

from ai.quiz_generator import generate_quiz
from ai.evaluator import evaluate_candidate

app = FastAPI(
    title="TriCareer AI Quiz API",
    version="1.0.0"
)




class CandidateRequest(BaseModel):
    candidate_id: int


class EvaluationRequest(BaseModel):
    candidate_id: int
    questions_answers: List[dict]




@app.get("/")
def home():

    return {
        "message": "AI Quiz API Running"
    }




@app.post("/generate-quiz")
def generate_candidate_quiz(request: CandidateRequest):

    candidate = get_candidate_by_id(request.candidate_id)

    if candidate is None:

        raise HTTPException(
            status_code=404,
            detail="Candidate not found"
        )

    questions = generate_quiz(candidate["Skills"])

    return {
        "candidate": {
            "id": candidate["CandidateId"],
            "firstname": candidate["FirstName"],
            "lastname": candidate["LastName"],
            "skills": candidate["Skills"]
        },
        "questions": questions
    }



@app.post("/evaluate-quiz")
def evaluate_quiz(request: EvaluationRequest):

    candidate = get_candidate_by_id(request.candidate_id)

    if candidate is None:

        raise HTTPException(
            status_code=404,
            detail="Candidate not found"
        )

    formatted_text = ""

    for item in request.questions_answers:

        formatted_text += f"""
Question:
{item['question']}

Candidate Answer:
{item['answer']}

"""

    report = evaluate_candidate(formatted_text)

    return {
        "candidate_id": request.candidate_id,
        "report": report
    }