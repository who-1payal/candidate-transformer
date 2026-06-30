from normalizers.email import normalize_emails
from normalizers.phone import normalize_phones
from normalizers.skills import normalize_skills


def normalize_candidate(candidate):
    """
    Normalize all candidate fields.
    """

    candidate["emails"] = normalize_emails(candidate["emails"])
    candidate["phones"] = normalize_phones(candidate["phones"])
    candidate["skills"] = normalize_skills(candidate["skills"])

    return candidate