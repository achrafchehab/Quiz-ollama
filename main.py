from db.queries import get_candidate_by_id

from services.quiz_service import start_quiz


def main():

    print("========= AI Quiz Agent =========")

    candidate_id = int(input("Enter Candidate ID: "))

    candidate = get_candidate_by_id(candidate_id)

    if candidate is None:

        print("Candidate not found")

        return

    start_quiz(candidate)


if __name__ == "__main__":

    main()