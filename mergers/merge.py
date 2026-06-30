from copy import deepcopy
def merge_candidates(csv_candidate, pdf_candidate):
    """
    Merge two candidate profiles into one canonical profile.
    """

    merged = deepcopy(csv_candidate)

    # Full Name
    if not merged["full_name"]:
        merged["full_name"] = pdf_candidate["full_name"]

    # Emails
    merged["emails"] = list(
        set(csv_candidate["emails"] + pdf_candidate["emails"])
    )

    # Phones
    merged["phones"] = list(
        set(csv_candidate["phones"] + pdf_candidate["phones"])
    )

    # Skills
    existing = {skill["name"] for skill in merged["skills"]}

    for skill in pdf_candidate["skills"]:
        if skill["name"] not in existing:
            merged["skills"].append(skill)

    # Experience
    merged["experience"].extend(pdf_candidate["experience"])

    return merged