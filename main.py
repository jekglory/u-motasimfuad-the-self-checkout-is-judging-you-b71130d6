"""Self-checkout one-liner for make.fun's "The Self-Checkout Is Judging You".

Writes a single original remark from a judgmental self-checkout machine
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Pure Python stdlib, deterministic: the same fixed string every run.
The output directory is provided by the grader and is never deleted,
recreated, or emptied by this program; files are only written inside it.
"""

import os

LINE = "Twelve yoghurts and nothing else. Unexpected item in the bagging area: a balanced diet."


def main():
    # One line, at most 200 characters, no trailing newline: the entry
    # is the remark itself, nothing else.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
