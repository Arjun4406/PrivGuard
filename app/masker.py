import re

from app.detectors.regex import PATTERNS


def mask(text: str) -> tuple[str, dict[str, str]]:
    """Replaces personal data with placeholders.
    Returns: (masked_text, {placeholder: original_value})
    """
    mapping: dict[str, str] = {}

    for label, pattern in PATTERNS.items():
        seen: dict[str, str] = {} 

        def replace(match):
            value = match.group()
            if value not in seen:
                seen[value] = f"[{label}_{len(seen) + 1}]"
                mapping[seen[value]] = value
            return seen[value]

        text = re.sub(pattern, replace, text)

    return text, mapping


def restore(text: str, mapping: dict[str, str]) -> str:
    """Puts the original values back in place of placeholders."""
    for placeholder, value in mapping.items():
        text = text.replace(placeholder, value)
    return text
