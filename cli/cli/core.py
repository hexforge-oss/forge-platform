def normalize(text: str) -> str:
    return " ".join(text.strip().lower().split())


def chunk(items, size):
    for i in range(0, len(items), size):
        yield items[i:i + size]
# minor wording


def safe_normalize(text):
    return normalize(text) if text else ""
# left a note for myself
# minor wording
