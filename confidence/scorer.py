def assign_confidence(candidate):

    provenance = []
    field_confidence = {}

    if candidate["full_name"]:
        field_confidence["full_name"] = 0.95
        provenance.append({
            "field": "full_name",
            "source": "Recruiter CSV",
            "method": "Exact Match"
        })

    if candidate["emails"]:
        field_confidence["emails"] = 0.98
        provenance.append({
            "field": "emails",
            "source": "Recruiter CSV",
            "method": "Exact Match"
        })

    if candidate["phones"]:
        field_confidence["phones"] = 0.98
        provenance.append({
            "field": "phones",
            "source": "Recruiter CSV",
            "method": "Phone Normalization"
        })

    if candidate["skills"]:
        field_confidence["skills"] = 0.80
        provenance.append({
            "field": "skills",
            "source": "Resume PDF",
            "method": "Keyword Extraction"
        })

    candidate["field_confidence"] = field_confidence
    candidate["provenance"] = provenance

    values = field_confidence.values()

    candidate["overall_confidence"] = (
        round(sum(values) / len(values), 2)
        if values else 0
    )

    return candidate