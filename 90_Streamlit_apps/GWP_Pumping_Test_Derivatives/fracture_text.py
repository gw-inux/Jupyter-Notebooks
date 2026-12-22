"""Language resources for the fractured-aquifer chapter and its shared lesson."""
import json
import re
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
MD_DIR = ASSETS / "md" / "fractured"
LANGUAGES = ("en", "de", "it", "es", "pt", "fr", "zh", "ar", "ur", "hi", "ru", "fa")


def read_lesson(name, lang="en", block=None, directory=None):
    """Read name_lang.md. Missing or empty files and named sections fall back to English."""
    if not re.fullmatch(r"[a-z0-9_]+", name):
        raise ValueError(f"Unknown lesson name {name!r}")
    for code in dict.fromkeys((lang if lang in LANGUAGES else "en", "en")):
        path = (directory or MD_DIR) / f"{name}_{code}.md"
        if path.is_file():
            content = path.read_text(encoding="utf-8-sig")
            if block:
                _, _, content = content.partition(f"<!-- {block} -->")
                content = content.split("<!--", 1)[0]
            if content.strip():
                return content.strip()
    raise FileNotFoundError(f"Missing English text for {name} ({block})")


def labels_for(lang, catalog="fracture_ui"):
    """Localize the visible label only. Options and solver arguments stay canonical."""
    labels = json.loads((ASSETS / "i18n" / f"{catalog}.json").read_text(encoding="utf-8"))
    return lambda label: labels.get(label, {}).get(lang) or label
