import pdfplumber
import re

from models.candidate import create_candidate


def extract_pdf(file_path):

    candidate = create_candidate()

    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    emails = re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    phones = re.findall(r'\+?\d[\d\s-]{8,}\d', text)

    lines = [line.strip() for line in text.split("\n") if line.strip()]

    if lines:
        candidate["full_name"] = lines[0]

    candidate["emails"] = emails
    candidate["phones"] = phones

    known_skills = [
        "Python",
        "SQL",
        "Machine Learning",
        "Data Analysis",
        "Java",
        "C++",
        "Power BI",
        "Tableau"
    ]

    for skill in known_skills:
        if skill.lower() in text.lower():
            candidate["skills"].append({
                "name": skill,
                "confidence": 0.80,
                "sources": ["Resume PDF"]
            })

    return candidate