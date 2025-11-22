def clean_text(text: str):
    if not text:
        return ""
    return " ".join(text.split())
