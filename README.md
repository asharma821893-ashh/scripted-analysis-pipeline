# Scripted Analysis Pipeline — UpStartInterns Task 03

A small, reproducible Python pipeline that extends the FASTA-based DNA sequence
analysis from Task 01. It reads FASTA records, validates and normalizes them,
calculates basic sequence statistics, preserves an intermediate FASTA file,
and writes CSV and text reports.

## Pipeline stages

1. Read and validate the input FASTA file.
2. Save normalized sequences to `results/intermediate/normalized.fasta`.
3. Calculate sequence length, A/T/G/C/N counts, and GC content.
4. Write `results/sequence_statistics.csv` and `results/summary.txt`.

## Requirements

- Python 3.10 or newer
- No third-party packages (Python standard library only)

## Run from a clean checkout

```bash
python main.py
```

To use another FASTA file:

```bash
python main.py --input path/to/your_sequences.fasta
```

All default paths and analysis parameters are centralized in `config.py`.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Input format and validation

Input must be FASTA. This starter version accepts DNA symbols `A`, `T`, `G`,
`C`, and `N` (case-insensitive). `N` is counted as an ambiguous base and is
excluded from the GC-content denominator. Other symbols are rejected so that
unexpected input is not silently misreported.

## Output files

- `results/intermediate/normalized.fasta` — validated, uppercase FASTA records.
- `results/sequence_statistics.csv` — one row per sequence.
- `results/summary.txt` — readable run summary.

Generated results are excluded from Git by `.gitignore`; they are recreated
when the pipeline runs.

## Reproducibility notes

- Configuration is centralized in `config.py`.
- The pipeline uses only the Python standard library.
- Input validation stops the run with a clear error if the FASTA file is
  missing, malformed, empty, or contains unsupported symbols.
- Intermediate and final outputs are generated in a deterministic order.

## Scope note

This implementation is based on the documented Task 01 FASTA analysis
(length, GC content, nucleotide composition, and reporting) and the visible
Task 03 requirements. If the internship's separate Bioinformatics brief
specifies additional analyses or a different input format, update the scope
only after checking that brief or asking the program support team.

## Project origin

Built as a Task 03 extension of the author's Task 01 Sequence Handling work.
