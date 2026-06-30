# Multi-Source Candidate Data Transformer

## Overview

This project transforms candidate information from multiple structured and unstructured sources into a single canonical candidate profile.

It demonstrates a modular data processing pipeline including extraction, normalization, merging, confidence scoring, provenance tracking, configurable output projection, and schema validation.

---

## Features

- Structured source support (Recruiter CSV)
- Unstructured source support (Resume PDF)
- Data normalization
  - Email normalization
  - Phone number normalization (E.164)
  - Skill normalization
- Candidate profile merging
- Conflict resolution
- Confidence scoring
- Provenance tracking
- Runtime configurable output
- Schema validation
- JSON output generation
- Command-line interface (CLI)

---

## Project Structure

```text
candidate-transformer/
│
├── confidence/
├── config/
├── data/
├── extractors/
├── mergers/
├── models/
├── normalizers/
├── output/
├── projector/
├── tests/
├── validator/
│
├── output_writer.py
├── main.py
├── requirements.txt
└── README.md
```

---

## Pipeline

```
Input Sources
      │
      ▼
Extraction
      │
      ▼
Normalization
      │
      ▼
Merge Engine
      │
      ▼
Confidence & Provenance
      │
      ▼
Projection Layer
      │
      ▼
Validation
      │
      ▼
JSON Output
```

---

## Installation

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run

Default execution:

```bash
python main.py
```

Using a custom configuration:

```bash
python main.py --config config/custom.json
```

Using custom input files:

```bash
python main.py --csv data/recruiter.csv --resume data/resume.pdf
```

---

## Output

The generated candidate profile is saved to:

```
output/result.json
```

---

## Assumptions

- Recruiter CSV is considered more reliable than Resume PDF.
- Missing values do not overwrite existing values.
- Duplicate skills are removed after normalization.
- Phone numbers are converted to E.164 format.
- Emails are converted to lowercase and deduplicated.

---

## Technologies Used

- Python 3
- pandas
- pdfplumber
- phonenumbers
- python-dateutil
- jsonschema

---

## Future Improvements

- LinkedIn profile ingestion
- GitHub profile ingestion
- OCR support for scanned resumes
- Fuzzy candidate matching
- AI-based skill extraction
- Advanced conflict resolution