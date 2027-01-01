from pathlib import Path
import unittest


class MetadataEntryTest(unittest.TestCase):
    def test_pdffields_listing(self):
        readme = (Path(__file__).resolve().parents[1] / "README.md").read_text()
        section = readme.split("\n## Metadata & File Analysis\n", 1)[1].split("\n## ", 1)[0]
        entries = [line for line in section.splitlines() if line.startswith("- [")]
        entry = (
            "- [PDFFields JPG Firewall](https://www.pdffields.com/jpg-compressor)"
            " - Inspects JPEG metadata and removes EXIF, GPS and XMP data in the browser."
        )
        self.assertEqual(readme.count("[PDFFields JPG Firewall]"), 1)
        index = entries.index(entry)
        self.assertTrue(entries[index - 1].startswith("- [Narqo]"))
        self.assertTrue(entries[index + 1].startswith("- [WhatsInMyFile]"))
