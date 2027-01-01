"""FASTA reading, validation, and normalized intermediate-file writing."""
from pathlib import Path
from config import VALID_DNA_SYMBOLS

def read_fasta(path: Path) -> dict[str, str]:
    """Read a FASTA file into {record_id: sequence}; reject malformed input."""
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"Input FASTA file not found: {path}")

    records: dict[str, str] = {}
    current_id = None
    chunks: list[str] = []

    def save_current():
        if current_id is not None:
            sequence = "".join(chunks).upper()
            if not sequence:
                raise ValueError(f"Sequence '{current_id}' is empty.")
            invalid = sorted(set(sequence) - VALID_DNA_SYMBOLS)
            if invalid:
                raise ValueError(
                    f"Sequence '{current_id}' contains unsupported symbols: "
                    + ", ".join(invalid)
                )
            records[current_id] = sequence

    with path.open("r", encoding="utf-8") as handle:
        for line_number, raw_line in enumerate(handle, start=1):
            line = raw_line.strip()
            if not line:
                continue
            if line.startswith(">"):
                save_current()
                header = line[1:].strip()
                if not header:
                    raise ValueError(f"Missing FASTA header at line {line_number}.")
                current_id = header.split()[0]
                if current_id in records:
                    raise ValueError(f"Duplicate FASTA ID: {current_id}")
                chunks = []
            else:
                if current_id is None:
                    raise ValueError(
                        f"Sequence data before first FASTA header at line {line_number}."
                    )
                chunks.append("".join(line.split()))

    save_current()
    if not records:
        raise ValueError("No FASTA records were found.")
    return records

def write_fasta(records: dict[str, str], path: Path) -> None:
    """Write normalized FASTA records, wrapping sequence lines at 60 chars."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for record_id, sequence in records.items():
            handle.write(f">{record_id}\n")
            for start in range(0, len(sequence), 60):
                handle.write(sequence[start:start + 60] + "\n")
