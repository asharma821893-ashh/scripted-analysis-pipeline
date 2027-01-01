"""Write machine-readable and human-readable analysis reports."""
import csv
from pathlib import Path

FIELDS = [
    "sequence_id", "length", "A", "T", "G", "C", "N",
    "GC_content_percent", "ambiguous_bases",
]

def write_csv(rows: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with Path(path).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)

def write_summary(rows: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    total_bases = sum(row["length"] for row in rows)
    mean_gc = (
        sum(row["GC_content_percent"] for row in rows) / len(rows)
        if rows else 0
    )
    with Path(path).open("w", encoding="utf-8") as handle:
        handle.write("DNA SEQUENCE ANALYSIS SUMMARY\n")
        handle.write("=" * 34 + "\n")
        handle.write(f"Number of sequences: {len(rows)}\n")
        handle.write(f"Total sequence length: {total_bases}\n")
        handle.write(f"Mean per-sequence GC content: {mean_gc:.2f}%\n\n")
        handle.write("Per-sequence results\n")
        handle.write("-" * 34 + "\n")
        for row in rows:
            handle.write(
                f"{row['sequence_id']}: length={row['length']}, "
                f"GC={row['GC_content_percent']:.2f}%, "
                f"A={row['A']} T={row['T']} G={row['G']} C={row['C']} "
                f"N={row['N']}\n"
            )
