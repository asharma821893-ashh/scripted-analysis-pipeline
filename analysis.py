"""Basic DNA sequence statistics, extending the Task 01 analysis."""
from collections import Counter
from config import GC_DECIMAL_PLACES

def analyze_sequence(record_id: str, sequence: str) -> dict:
    counts = Counter(sequence)
    length = len(sequence)
    canonical_count = sum(counts[base] for base in "ATGC")
    gc_count = counts["G"] + counts["C"]
    gc_content = (gc_count / canonical_count * 100) if canonical_count else 0.0

    return {
        "sequence_id": record_id,
        "length": length,
        "A": counts["A"],
        "T": counts["T"],
        "G": counts["G"],
        "C": counts["C"],
        "N": counts["N"],
        "GC_content_percent": round(gc_content, GC_DECIMAL_PLACES),
        "ambiguous_bases": counts["N"],
    }

def analyze_records(records: dict[str, str]) -> list[dict]:
    return [analyze_sequence(record_id, sequence)
            for record_id, sequence in records.items()]
