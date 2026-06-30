import argparse
import json
from extractors.csv_extractor import extract_csv
from extractors.pdf_extractor import extract_pdf

from normalizers.normalize import normalize_candidate

from mergers.merge import merge_candidates

from confidence.scorer import assign_confidence

from projector.projector import project_candidate

from validator.validator import validate_candidate

from output_writer import save_output


def main():

    # -----------------------------
    # Command Line Arguments
    # -----------------------------
    parser = argparse.ArgumentParser(
        description="Multi-Source Candidate Data Transformer"
    )

    parser.add_argument(
        "--csv",
        default="data/recruiter.csv",
        help="Path to recruiter CSV"
    )

    parser.add_argument(
        "--resume",
        default="data/resume.pdf",
        help="Path to resume PDF"
    )

    parser.add_argument(
        "--config",
        default="config/custom.json",
        help="Projection configuration file"
    )

    args = parser.parse_args()

    # -----------------------------
    # Extraction
    # -----------------------------
    csv_candidate = extract_csv(args.csv)

    pdf_candidate = extract_pdf(args.resume)

    # -----------------------------
    # Normalization
    # -----------------------------
    csv_candidate = normalize_candidate(csv_candidate)

    pdf_candidate = normalize_candidate(pdf_candidate)

    # -----------------------------
    # Merge
    # -----------------------------
    merged = merge_candidates(csv_candidate, pdf_candidate)

    # -----------------------------
    # Confidence & Provenance
    # -----------------------------
    merged = assign_confidence(merged)

    # -----------------------------
    # Projection
    # -----------------------------
    projected = project_candidate(
        merged,
        args.config
    )

    # -----------------------------
    # Validation
    # -----------------------------
    validate_candidate(projected)

    # -----------------------------
    # Save Output
    # -----------------------------
    save_output(
        projected,
        "output/result.json"
    )

    print("\nOutput successfully saved to output/result.json\n")

    print("Projected Candidate:\n")
    print(json.dumps(projected, indent=4))


if __name__ == "__main__":
    main()