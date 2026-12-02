"""Funniest One-Line Programmer Horoscope (make.fun entry V1).

A program that writes one line, a horoscope for a programmer, to
/output/entry.txt: a sprint retrospective where the ticket from last
retro returns, older and angrier, and outlives you.

Python 3.13, standard library only. No network, no dependencies,
no randomness, no timestamps: every run writes the same bytes.
"""

import os
from pathlib import Path

TEXT = (
    "Saturn enters your sprint retrospective: the ticket from last retro "
    "will return, older and angrier \u2014 and it will outlive you."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    code_points = len(TEXT)
    assert 1 <= code_points <= 159, f"text is {code_points} code points"
    assert TEXT.strip(), "text must not be only white space"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TEXT, encoding="utf-8")
    # Berkas keluaran harus terbaca semua pengguna (mode 0644) apa pun
    # umask sandbox-nya; folder /output 0755.
    os.chmod(OUTPUT_PATH.parent, 0o755)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
