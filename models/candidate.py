import uuid
def create_candidate():
    """
    Creates an empty canonical candidate record.
    """

    return {
        "candidate_id": str(uuid.uuid4()),
        "full_name": None,
        "emails": [],
        "phones": [],
        "location": {},
        "links": {},
        "headline": None,
        "years_experience": None,
        "skills": [],
        "experience": [],
        "education": [],
        "provenance": [],
        "overall_confidence": 0.0
    }