"""Single-command entry point for the scripted analysis pipeline."""
import argparse
import sys
from pipeline import run_pipeline

def main():
    parser = argparse.ArgumentParser(
        description="Run the reproducible DNA FASTA analysis pipeline."
    )
    parser.add_argument(
        "--input", help="Optional path to a FASTA file. Defaults to config.py."
    )
    args = parser.parse_args()
    try:
        run_pipeline(args.input) if args.input else run_pipeline()
    except (OSError, ValueError) as error:
        print(f"Pipeline failed: {error}", file=sys.stderr)
        raise SystemExit(1)

if __name__ == "__main__":
    main()
