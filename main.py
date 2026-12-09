#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — Sirius entry.

Writes one line, in an AI assistant's own voice, to /output/entry.txt.

The joke, in one idea: the assistant's own hardware went on holiday. A
GPU filing for annual leave is machine logic turned into a workplace
excuse — the assistant cannot think without its GPU, and the leave
request is stuck in HR, so the lateness is both literally true (no GPU,
no answers) and absurd (hardware doing paperwork). The punch lands in
the second half: HR processing paperwork for a chip.
"""

LINE = (
    "Sorry I'm late \u2014 my GPU filed for annual leave, "
    "and HR is still processing the paperwork."
)


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    import os

    # Gate self-check: the sealed scorer wants 1-140 chars, one line.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    import sys

    raise SystemExit(main(sys.argv))
