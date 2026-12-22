"""Write the fifteenth reserve one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "My landlord read your text while fixing my sink, and now he knocks "
    "twice and asks if 'the reply lady' has forgiven me."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
