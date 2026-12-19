"""Print the outage alert entry to /output/entry.txt.

One line, three words, then a brief parenthetical reason. The canary
deploy is the alert; promoting it anyway is the human failure the
parenthesis adds. Deterministic: same bytes every run.
"""

import os

LINE = "Canary Died First (we promoted it anyway)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
