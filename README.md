# QR Code Generator for Python

A lightweight QR generation library and command-line tool. Generate PNG and SVG files, customize colors and error correction, print terminal previews, and build QR payloads for Wi-Fi, contacts, email, and SMS.

## Features

- **Reusable Python API** and the `qrgen` command-line interface.
- **PNG and SVG output**, individually or together.
- **Styling:** foreground/background colors, scale, and quiet-zone size.
- **QR controls:** error-correction level (L/M/Q/H) and optional version (1–40).
- **Specialized payloads:** Wi-Fi, vCard contacts, email, and SMS.
- **Terminal output** for quick previews.
- Input validation and automated tests across supported Python versions.

## Installation

```bash
python -m pip install qr-code-generator-python-hk
```

## CLI usage

Generate both formats:

```bash
qrgen "https://example.com" --output output/site
```

Choose one format and style it:

```bash
qrgen "Hello from Python" --format png --scale 12 \
  --foreground "#17324d" --background "#ffffff" --error-correction H
```

Print a terminal preview:

```bash
qrgen "Hello terminal" --format terminal
```

Create a Wi-Fi QR code:

```bash
qrgen "Guest Wi-Fi" --type wifi --security WPA --password "change-me" \
  --output output/guest-wifi
```

Create an open-network QR code:

```bash
qrgen "Guest Wi-Fi" --type wifi --security NOPASS --output output/guest
```

Create email, SMS, or contact QR codes:

```bash
qrgen "team@example.com" --type email --subject "Hello" --body "Scan to email"
qrgen "+15551234567" --type sms --body "Hello"
qrgen "Ada Lovelace" --type vcard --email "ada@example.com" --phone "+15551234567"
```

The original script entry point remains supported:

```bash
python main.py "https://example.com" --output output/site
```

## Python API

```python
from qr_code_generator import save_qr, wifi_payload

payload = wifi_payload("Office", "correct-horse-battery", security="WPA")
files = save_qr(
    payload,
    "output/office",
    formats=("png", "svg"),
    scale=10,
    error_correction="H",
    foreground="#17324d",
    background="#ffffff",
)
print(files)
```

Additional helpers: `vcard_payload()`, `email_payload()`, `sms_payload()`, `generate_qr()`, and `terminal_qr()`.

## Development

```bash
git clone https://github.com/harshit2k9/QRCodeGeneratorPython.git
cd QRCodeGeneratorPython
python -m venv .venv
# Activate the environment, then:
python -m pip install -e .
python -m unittest discover -s tests -v
python -m pip install build
python -m build
```

GitHub Actions runs the test suite and builds distributions on Python 3.9–3.13.

## PyPI publishing

A GitHub Actions workflow is included for publishing tagged GitHub Releases through PyPI Trusted Publishing (OIDC); no long-lived PyPI token is stored in GitHub. Before the first release, configure the pending publisher on PyPI for:

- Owner: `harshit2k9`
- Repository: `QRCodeGeneratorPython`
- Workflow: `publish.yml`
- Environment: `pypi`

Then publish a GitHub Release using the version in `pyproject.toml`. The first public upload still requires the PyPI project name to be available and the publisher to be configured by the account owner.

## License

No license has been declared for this repository yet. Please add a license before encouraging third-party reuse.
