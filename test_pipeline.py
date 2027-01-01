import tempfile
import unittest
from pathlib import Path

from fasta_utils import read_fasta, write_fasta
from analysis import analyze_sequence

class TestFastaPipeline(unittest.TestCase):
    def test_read_and_normalize_fasta(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "input.fasta"
            source.write_text(">seq1 description\natgc\n", encoding="utf-8")
            self.assertEqual(read_fasta(source), {"seq1": "ATGC"})

    def test_reject_invalid_symbol(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "bad.fasta"
            source.write_text(">seq1\nATGX\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                read_fasta(source)

    def test_statistics(self):
        result = analyze_sequence("seq1", "AAGC")
        self.assertEqual(result["length"], 4)
        self.assertEqual(result["GC_content_percent"], 50.0)
        self.assertEqual(result["A"], 2)

if __name__ == "__main__":
    unittest.main()
