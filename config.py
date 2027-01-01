"""Central configuration for the analysis pipeline."""
from pathlib import Path

# All user-editable parameters are kept here.
PROJECT_ROOT = Path(__file__).resolve().parent
INPUT_FASTA = PROJECT_ROOT / "data" / "sample.fasta"
OUTPUT_DIR = PROJECT_ROOT / "results"
INTERMEDIATE_DIR = OUTPUT_DIR / "intermediate"

NORMALIZED_FASTA = INTERMEDIATE_DIR / "normalized.fasta"
CSV_REPORT = OUTPUT_DIR / "sequence_statistics.csv"
SUMMARY_REPORT = OUTPUT_DIR / "summary.txt"

VALID_DNA_SYMBOLS = set("ACGTN")
GC_DECIMAL_PLACES = 2
