"""Command-line interface."""
import argparse
from pathlib import Path
from .core import save_qr, terminal_qr
from .payloads import email_payload, sms_payload, vcard_payload, wifi_payload

def build_parser():
    parser = argparse.ArgumentParser(prog="qrgen", description="Generate styled QR codes as SVG and/or PNG.")
    parser.add_argument("content", nargs="?", help="Text, URL, Wi-Fi SSID, email, or contact name")
    parser.add_argument("--output", default="quickresponse", help="Output filename stem")
    parser.add_argument("--format", choices=("png", "svg", "both", "terminal"), default="both")
    parser.add_argument("--scale", type=int, default=8, help="Output scale (1-50)")
    parser.add_argument("--error-correction", choices=("L", "M", "Q", "H"), default="H")
    parser.add_argument("--version", type=int, help="QR version (1-40)")
    parser.add_argument("--foreground", default="#000000")
    parser.add_argument("--background", default="#ffffff")
    parser.add_argument("--quiet-zone", type=int, default=4)
    parser.add_argument("--type", choices=("text", "wifi", "email", "sms", "vcard"), default="text")
    parser.add_argument("--password", default="")
    parser.add_argument("--security", choices=("WPA", "WEP", "NOPASS"), default="WPA")
    parser.add_argument("--hidden", action="store_true")
    parser.add_argument("--subject", default="")
    parser.add_argument("--body", default="")
    parser.add_argument("--phone", default="")
    parser.add_argument("--email", default="")
    parser.add_argument("--organization", default="")
    return parser

def main():
    parser = build_parser()
    args = parser.parse_args()
    try:
        if args.content is None or not args.content.strip():
            parser.error("content must be supplied and must not be blank")
        if args.type == "wifi":
            content = wifi_payload(args.content, args.password, security=args.security, hidden=args.hidden)
        elif args.type == "email":
            content = email_payload(args.content, subject=args.subject, body=args.body)
        elif args.type == "sms":
            content = sms_payload(args.phone or args.content, message=args.body)
        elif args.type == "vcard":
            content = vcard_payload(args.content, phone=args.phone, email=args.email, organization=args.organization)
        else:
            content = args.content
        if args.format == "terminal":
            print(terminal_qr(content, error_correction=args.error_correction))
            return
        formats = ("png", "svg") if args.format == "both" else (args.format,)
        paths = save_qr(content, Path(args.output), formats=formats, scale=args.scale,
                        error_correction=args.error_correction, version=args.version,
                        foreground=args.foreground, background=args.background, quiet_zone=args.quiet_zone)
        print("Created " + " and ".join(str(path) for path in paths))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))

if __name__ == "__main__":
    main()
