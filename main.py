"""One Funny Line - entry program.

Writes a single original one-liner to /output/entry.txt.
The line must be 1-200 UTF-8 characters, non-whitespace.
"""

import os

LINE = "I bought a standing desk to get healthier. Now I just slouch vertically."

def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line length {len(text)} out of gate"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
