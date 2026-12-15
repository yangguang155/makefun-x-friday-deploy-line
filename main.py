"""One line on deploying on a Friday.

Sixty-nine characters of real pain.
"""

import os

ENTRY = (
    "A Friday deploy is how you turn "
    "'have a great weekend' into a threat."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
