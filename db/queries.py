from db.connection import conn


def get_all_candidates_matchcv():

    cursor = conn.cursor()

    query = """
    SELECT 
        m.Id,
        m.ApplicationID,
        m.JobPostingID,
        m.CandidateId,
        m.Skills,
        m.Matching_Score,
        c.FirstName,
        c.LastName,
        c.Email
    FROM MatchCV m
    INNER JOIN Candidate c
        ON m.CandidateId = c.CandidateId
    """

    cursor.execute(query)

    columns = [column[0] for column in cursor.description]

    results = []

    for row in cursor.fetchall():
        results.append(dict(zip(columns, row)))

    return results


def get_candidate_by_id(candidate_id):

    cursor = conn.cursor()

    query = """
    SELECT 
        m.Id,
        m.ApplicationID,
        m.JobPostingID,
        m.CandidateId,
        m.Skills,
        m.Matching_Score,
        c.FirstName,
        c.LastName,
        c.Email
    FROM MatchCV m
    INNER JOIN Candidate c
        ON m.CandidateId = c.CandidateId
    WHERE m.CandidateId = ?
    """

    cursor.execute(query, (candidate_id,))

    row = cursor.fetchone()

    if not row:
        return None

    columns = [column[0] for column in cursor.description]

    return dict(zip(columns, row))