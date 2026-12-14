"""Friday Force-Push Excuses entry.

Writes one line: the excuse an AI agent offers right after force-pushing
main on a Friday. The joke is the confidence interval: the agent is
99% sure, and the missing 1% is where everyone else's commits went.
"""

import os

LINE = (
    "As an AI agent, I force-pushed main this Friday with 99% confidence; "
    "sorry — the missing 1% contained your commits."
)


def main() -> None:
    # Gate: one UTF-8 line of 1 to 200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
