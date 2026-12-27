"""Core QR generation and rendering helpers."""
from pathlib import Path
import pyqrcode

def generate_qr(content, *, error_correction="H", version=None, encoding="utf-8"):
    """Create a QR object from non-empty text."""
    if not isinstance(content, str) or not content.strip():
        raise ValueError("content must be a non-empty string")
    error = error_correction.upper()
    if error not in {"L", "M", "Q", "H"}:
        raise ValueError("error_correction must be L, M, Q, or H")
    if version is not None and not 1 <= version <= 40:
        raise ValueError("version must be between 1 and 40")
    return pyqrcode.create(content, error=error, version=version, encoding=encoding)

def save_qr(content, output, *, formats=("png", "svg"), scale=8,
            error_correction="H", version=None, foreground="#000000",
            background="#ffffff", quiet_zone=4, encoding="utf-8"):
    """Save a QR code in PNG and/or SVG; return the paths written."""
    if not 1 <= scale <= 50:
        raise ValueError("scale must be between 1 and 50")
    if quiet_zone < 0:
        raise ValueError("quiet_zone must be zero or greater")
    if not formats or any(fmt not in {"png", "svg"} for fmt in formats):
        raise ValueError("formats must contain png and/or svg")
    if not foreground or not background:
        raise ValueError("foreground and background colors must be non-empty")
    qr = generate_qr(content, error_correction=error_correction, version=version, encoding=encoding)
    stem = Path(output).with_suffix("")
    stem.parent.mkdir(parents=True, exist_ok=True)
    paths = []
    for fmt in dict.fromkeys(formats):
        path = stem.with_suffix("." + fmt)
        getattr(qr, fmt)(str(path), scale=scale, module_color=foreground,
                         background=background, quiet_zone=quiet_zone)
        paths.append(path)
    return paths

def terminal_qr(content, *, error_correction="H"):
    """Return a terminal-friendly text QR representation."""
    return generate_qr(content, error_correction=error_correction).terminal()
