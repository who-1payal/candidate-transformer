"""
CSV Extractor

Reads recruiter CSV data and converts it into
the canonical candidate model.
"""

import pandas as pd
from models.candidate import create_candidate


def extract_csv(file_path):
    candidate = create_candidate()

    df = pd.read_csv(file_path)

    if df.empty:
        return candidate

    row = df.iloc[0]

    candidate["full_name"] = row["name"]
    candidate["emails"] = [row["email"]]
    candidate["phones"] = [row["phone"]]
    candidate["headline"] = row["title"]

    candidate["experience"].append({
        "company": row["current_company"],
        "title": row["title"],
        "start": None,
        "end": None,
        "summary": None
    })

    return candidate