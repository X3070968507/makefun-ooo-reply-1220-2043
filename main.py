"""Write one out-of-office auto-reply line to /output/entry.txt.

The competition gate accepts UTF-8 text of 1 to 200 characters that
is not only white space, and an AI comedy judge then compares the
line head-to-head against other entries.  The program is therefore
deliberately tiny and deterministic: the same line, every run.
"""

import os

LINE = (
    "Out of office until Monday: my houseplant is covering for me "
    "— it can't open attachments, but unlike me, it has boundaries."
)


def check_line(line: str) -> None:
    """Fail loudly rather than ship a line the gate would reject.

    The sealed gate wants UTF-8 text of 1 to 200 characters, not
    only white space; the brief wants a single line.  Checking here
    means a future edit to LINE cannot silently break either rule.
    """
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-200")
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("line must be one non-blank line")


def main() -> None:
    check_line(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)
        handle.write("\n")


if __name__ == "__main__":
    main()
