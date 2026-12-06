import re


def normalize_text(text: str | None) -> str:
    if text is None:
        return ''

    # Normalize curly and straight quotes to standard double quotes
    text = re.sub(r"[\u2018\u2019']", '"', text)
    text = re.sub(r"[\u201c\u201d]", '"', text)

    # Collapse all whitespace into a single space and convert to lowercase
    return re.sub(r'\s+', ' ', text).strip().lower()
