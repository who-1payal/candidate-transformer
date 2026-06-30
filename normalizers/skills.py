CANONICAL_SKILLS = {
    "python": "Python",
    "sql": "SQL",
    "machine learning": "Machine Learning",
    "ml": "Machine Learning",
    "data analysis": "Data Analysis",
    "power bi": "Power BI",
    "tableau": "Tableau"
}


def normalize_skills(skills):
    """
    Convert skill names to canonical form and remove duplicates.
    """

    normalized = []
    seen = set()

    for skill in skills:

        if isinstance(skill, dict):
            name = skill["name"]
        else:
            name = skill

        canonical = CANONICAL_SKILLS.get(name.lower(), name)

        if canonical not in seen:

            seen.add(canonical)

            normalized.append({
                "name": canonical,
                "confidence": 0.9,
                "sources": ["Normalized"]
            })

    return normalized