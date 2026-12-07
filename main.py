"""Entry for make.fun 'Your Cat's Name and Why It's Called That'.

Writes one line to /output/entry.txt: the cat's name and the real story
behind it. Bean was found inside a coffee sack at the market — small,
brown, exactly a bean — and the name stuck; the counter habit in the
closer is the same cat today. Short, specific, and told plainly.
"""

import os

LINE = (
    "Bean \u2014 found inside a coffee sack at the market, small, brown, "
    "and now impossible to keep off the counter."
)
assert 1 <= len(LINE) <= 280


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
