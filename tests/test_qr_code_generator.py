import tempfile
import unittest
from pathlib import Path

from qr_code_generator import (
    email_payload, generate_qr, save_qr, sms_payload, vcard_payload, wifi_payload
)


class PayloadTests(unittest.TestCase):
    def test_wifi_escaping(self):
        self.assertIn(r"S:Home\;WiFi;", wifi_payload("Home;WiFi", "secret"))

    def test_open_wifi(self):
        self.assertIn("T:NOPASS;", wifi_payload("Guest", security="nopass"))

    def test_vcard(self):
        self.assertIn("EMAIL:ada@example.com", vcard_payload("Ada Lovelace", email="ada@example.com"))

    def test_email(self):
        self.assertEqual(
            email_payload("a@example.com", subject="Hello world"),
            "mailto:a@example.com?subject=Hello%20world",
        )

    def test_sms(self):
        self.assertEqual(sms_payload("+123", message="Hi"), "SMSTO:+123:Hi")


class GenerationTests(unittest.TestCase):
    def test_validation(self):
        with self.assertRaises(ValueError):
            generate_qr(" ")
        with self.assertRaises(ValueError):
            generate_qr("hello", error_correction="X")

    def test_save_svg_and_png(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = save_qr(
                "https://example.com", Path(directory) / "sample",
                formats=("svg", "png"), scale=2
            )
            self.assertEqual({path.suffix for path in paths}, {".svg", ".png"})
            self.assertTrue(all(path.exists() and path.stat().st_size > 0 for path in paths))


if __name__ == "__main__":
    unittest.main()
