# Python QR Code Generator

A lightweight QR generation library and command-line tool. Generate PNG and SVG files, customize colors and error correction, print terminal previews, and build QR payloads for Wi-Fi, contacts, email and SMS.

## Features

- Reusable Python API and the `qrgen` command-line interface.
- PNG and SVG output.
- Styling controls for colors, scale and quiet-zone size.
- Error-correction levels (L/M/Q/H) and optional QR version (1–40).
- Specialized Wi-Fi, vCard, email and SMS payloads.
- Terminal previews, input validation and automated tests.

## Installation

```bash
python -m pip install qr-code-generator-python-hk
```

## CLI usage

```bash
qrgen "https://example.com" --output output/site
qrgen "Hello from Python" --format png --scale 12 --foreground "#17324d" --background "#ffffff" --error-correction H
qrgen "Guest Wi-Fi" --type wifi --security WPA --password "change-me" --output output/guest
```

## Python API

```python
from qr_code_generator import save_qr, wifi_payload

payload = wifi_payload("Office", "replace-this-value", security="WPA")
files = save_qr(payload, "output/office", formats=("png", "svg"), scale=10, error_correction="H")
print(files)
```

Additional helpers include `vcard_payload()`, `email_payload()`, `sms_payload()`, `generate_qr()` and `terminal_qr()`.

## Development

```bash
git clone https://github.com/harshit2k9/Python-QR-Code-Generator.git
cd Python-QR-Code-Generator
python -m venv .venv
python -m pip install -e .
python -m unittest discover -s tests -v
python -m pip install build
python -m build
```

GitHub Actions runs the test suite and builds distributions across supported Python versions.

## Project links

- [Source repository](https://github.com/harshit2k9/Python-QR-Code-Generator)
- [Issue tracker](https://github.com/harshit2k9/Python-QR-Code-Generator/issues)

No repository license is currently declared.
