"""Wi-Fi Password Punchline Sprint entry.

Writes one single-line joke about a Wi-Fi password to /output/entry.txt
(the path the grader reads), falling back to ./entry.txt for local runs.
"""

import os

JOKE = (
    'My Wi-Fi is "Apa?" ("What?"). Guests ask the password, '
    'I say "nihliataja" ("just look") and they glare at the router '
    "like it mocked them."
)

MAX_CHARS = 140


def validate(text: str) -> str:
    """Return text if it passes the gate, else raise ValueError."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-empty text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    for needle in ("Apa?", "nihliataja"):
        if needle not in text:
            raise ValueError(f"entry must keep the punchline word {needle!r}")
    text.encode("utf-8")  # must be encodable as UTF-8
    return text


def main() -> None:
    text = validate(JOKE)
    out_dir = os.environ.get("OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "."
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
