"""Reusable QR code generation library."""
from .core import generate_qr, save_qr, terminal_qr
from .payloads import email_payload, sms_payload, vcard_payload, wifi_payload
__all__ = ["generate_qr", "save_qr", "terminal_qr", "wifi_payload", "vcard_payload", "email_payload", "sms_payload"]
__version__ = "1.0.0"
