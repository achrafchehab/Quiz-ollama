from ai.quiz_generator import generate_quiz
from ai.evaluator import evaluate_candidate


def start_quiz(candidate):

    print("\n===================================")
    print(f"Candidate : {candidate['FirstName']} {candidate['LastName']}")
    print(f"Skills : {candidate['Skills']}")
    print("===================================\n")

    questions = generate_quiz(candidate["Skills"])

    if not questions:

        print("No questions generated.")

        return

    answers_data = []

    for index, question in enumerate(questions, start=1):

        print(f"\nQuestion {index}/10")
        print(question)

        answer = input("\nYour Answer: ")

        answers_data.append({
            "question": question,
            "answer": answer
        })

    formatted_text = ""

    for item in answers_data:

        formatted_text += f"""
Question:
{item['question']}

Candidate Answer:
{item['answer']}

"""

    print("\nGenerating final report...\n")

    report = evaluate_candidate(formatted_text)

    print("\n=========== FINAL REPORT ===========\n")
    print(report)