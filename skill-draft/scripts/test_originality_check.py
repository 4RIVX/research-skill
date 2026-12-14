"""Small standard-library tests for the original source-overlap scanner."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

SCANNER_PATH = Path(__file__).with_name("originality-check.py")
SCANNER_SPEC = importlib.util.spec_from_file_location("originality_check", SCANNER_PATH)
if SCANNER_SPEC is None or SCANNER_SPEC.loader is None:
    raise RuntimeError("could not load originality-check.py")
SCANNER = importlib.util.module_from_spec(SCANNER_SPEC)
SCANNER_SPEC.loader.exec_module(SCANNER)
jaccard = SCANNER.jaccard
source_files = SCANNER.source_files
token_shingles = SCANNER.token_shingles


class OriginalityCheckTests(unittest.TestCase):
    def test_whitespace_and_line_comments_do_not_hide_matching_logic(self) -> None:
        original = """
        function summarizeExposure(profile, reading) {
          const dailyDose = profile.hours * reading.pm25 * profile.breathingRate;
          const commuteImpact = profile.distance * profile.modeFactor;
          return { dailyDose, commuteImpact, estimated: true };
        }
        """
        reformatted = """
        // explanatory comment
        function summarizeExposure ( profile , reading ) {
        const dailyDose=profile.hours*reading.pm25*profile.breathingRate;
        const commuteImpact=profile.distance*profile.modeFactor;
        return {dailyDose,commuteImpact,estimated:true};
        }
        """
        self.assertEqual(jaccard(token_shingles(original), token_shingles(reformatted)), 1.0)

    def test_unrelated_code_has_no_shingle_similarity(self) -> None:
        left = "function scheduleOutdoorActivity(city, forecast) { return forecast.cleanWindow(city); }"
        right = "class InvoiceLedger { constructor(total) { this.balance = total; } }"
        self.assertEqual(jaccard(token_shingles(left), token_shingles(right)), 0.0)

    def test_source_scan_skips_markdown_and_vendor_directories(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = "const profile = buildHouseholdProfile(input);\n" * 12
            (root / "src").mkdir()
            (root / "node_modules" / "copy").mkdir(parents=True)
            (root / "src" / "app.ts").write_text(source, encoding="utf-8")
            (root / "node_modules" / "copy" / "vendor.ts").write_text(source, encoding="utf-8")
            (root / "README.md").write_text(source, encoding="utf-8")
            self.assertEqual([path.relative_to(root).as_posix() for path in source_files(root)], ["src/app.ts"])


if __name__ == "__main__":
    unittest.main()