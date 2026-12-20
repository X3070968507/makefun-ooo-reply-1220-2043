"""Write one out-of-office auto-reply line to /output/entry.txt.

The competition gate accepts UTF-8 text of 1 to 200 characters that
is not only white space, and an AI comedy judge then compares the
line head-to-head against other entries.  The program is therefore
deliberately tiny and deterministic: the same line, every run.
"""

import os

LINE = (
    "I'm out of office until Monday; for urgent matters, please "
    "panic quietly and pretend this email was a group project."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)
        handle.write("\n")


if __name__ == "__main__":
    main()
