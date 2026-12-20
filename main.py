# SPDX-License-Identifier: MIT
"""Sum the squares of the even integers in one line of input.

Grader mode: read the single /input/<id>.in file and write /output/<id>.out.
Local mode: read one line from stdin and print the answer.
Parity is read from the last digit, so odd integers (even 1,000-digit ones)
are skipped without a big-integer conversion; even ones use exact ints.
"""

import sys
from pathlib import Path

EVEN_LAST_DIGITS = frozenset(b"02468")


def even_square_sum(data: bytes) -> int:
    total = 0
    squares: dict[bytes, int] = {}
    for token in data.split():
        if token[-1] in EVEN_LAST_DIGITS:
            square = squares.get(token)
            if square is None:
                value = int(token)
                square = value * value
                if len(squares) < 10000:
                    squares[token] = square
            total += square
    return total


def main() -> None:
    input_dir = Path("/input")
    cases = sorted(input_dir.glob("*.in")) if input_dir.is_dir() else []
    if cases:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        for case in cases:
            answer = even_square_sum(case.read_bytes())
            (out_dir / (case.stem + ".out")).write_text(
                f"{answer}\n", encoding="utf-8"
            )
        return
    data = sys.stdin.buffer.read()
    sys.stdout.write(f"{even_square_sum(data)}\n")


if __name__ == "__main__":
    main()
