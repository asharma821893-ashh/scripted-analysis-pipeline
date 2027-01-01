"""Orchestrates the pipeline stages and preserves intermediate outputs."""
from config import (
    INPUT_FASTA, NORMALIZED_FASTA, CSV_REPORT, SUMMARY_REPORT,
)
from fasta_utils import read_fasta, write_fasta
from analysis import analyze_records
from reporting import write_csv, write_summary

def run_pipeline(input_path=INPUT_FASTA) -> list[dict]:
    print("[1/4] Reading and validating FASTA input...")
    records = read_fasta(input_path)

    print("[2/4] Saving normalized intermediate FASTA...")
    write_fasta(records, NORMALIZED_FASTA)

    print("[3/4] Calculating sequence statistics...")
    rows = analyze_records(records)

    print("[4/4] Writing reports...")
    write_csv(rows, CSV_REPORT)
    write_summary(rows, SUMMARY_REPORT)

    print(f"Completed: {len(rows)} sequence(s) analyzed.")
    print(f"Intermediate FASTA: {NORMALIZED_FASTA}")
    print(f"CSV report: {CSV_REPORT}")
    print(f"Summary report: {SUMMARY_REPORT}")
    return rows
