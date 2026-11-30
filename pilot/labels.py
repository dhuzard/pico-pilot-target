from pilot.normalize import normalize_label


def label_key(text: str) -> str:
    return normalize_label(text).replace(" ", "-")
