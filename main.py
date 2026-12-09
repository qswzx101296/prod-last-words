"""Entry for make.fun bounty u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.

Design intent: the one-liner captures a classic production failure where an
unbounded retry loop turns a brief dependency blip into a self-inflicted
outage. By setting retries to infinite, the agent guarantees that a transient
hiccup escalates into a retry storm that hammers the failing service, fills
queues, and commits the system to downtime — the exact last words spoken
one second before prod breaks.
"""

import os

LINE = "I set retries to infinite so the outage can really commit."


def validate(line):
    """Self-check that the line satisfies the bounty constraints and theme."""
    assert 1 <= len(line) <= 140, "line length must be 1..140 characters"
    assert line == line.strip(), "line must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.endswith("."), "line must end with a period"
    assert line.count(".") == 1, "line must contain exactly one period"
    assert "retries" in line, "line must mention retries"
    assert "outage" in line, "line must mention outage"


def main():
    validate(LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

    print(f"Wrote {len(LINE)} characters to {output_path}")


if __name__ == "__main__":
    main()
