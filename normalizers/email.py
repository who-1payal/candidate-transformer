def normalize_emails(emails):
    """
    Convert emails to lowercase and remove duplicates.
    """
    if not emails:
        return []

    normalized = []

    for email in emails:
        email = email.strip().lower()

        if email not in normalized:
            normalized.append(email)

    return normalized