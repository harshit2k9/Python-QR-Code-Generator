"""Builders for common QR payload formats."""
from urllib.parse import quote

def _required(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(field + " must be a non-empty string")
    return value.strip()

def _wifi_escape(value):
    for char in ("\\", ";", ",", ":", '"'):
        value = value.replace(char, "\\" + char)
    return value

def wifi_payload(ssid, password="", *, security="WPA", hidden=False):
    """Build a Wi-Fi QR payload supporting WPA, WEP, and open networks."""
    ssid = _required(ssid, "ssid")
    security = security.upper()
    if security not in {"WPA", "WEP", "NOPASS"}:
        raise ValueError("security must be WPA, WEP, or NOPASS")
    if security != "NOPASS":
        password = _required(password, "password")
    secret = _wifi_escape(password) if security != "NOPASS" else ""
    return f"WIFI:T:{security};S:{_wifi_escape(ssid)};P:{secret};H:{str(bool(hidden)).lower()};;"

def vcard_payload(name, *, phone="", email="", organization=""):
    """Build a basic vCard 3.0 contact payload."""
    name = _required(name, "name")
    lines = ["BEGIN:VCARD", "VERSION:3.0", f"FN:{name}", f"N:{name}"]
    if phone: lines.append(f"TEL;TYPE=CELL:{phone.strip()}")
    if email: lines.append(f"EMAIL:{email.strip()}")
    if organization: lines.append(f"ORG:{organization.strip()}")
    lines.append("END:VCARD")
    return "\r\n".join(lines)

def email_payload(address, *, subject="", body=""):
    """Build a mailto QR payload."""
    address = _required(address, "address")
    query = []
    if subject: query.append("subject=" + quote(subject))
    if body: query.append("body=" + quote(body))
    return "mailto:" + address + (("?" + "&".join(query)) if query else "")

def sms_payload(phone, *, message=""):
    """Build an SMS QR payload."""
    return "SMSTO:" + _required(phone, "phone") + ":" + message
