"""Tell a horror story whose final clause turns a routine bug fix into a trap."""

import os
from pathlib import Path


STORY = (
    "I fixed the badge reader's race condition before reading the comment "
    "thanking the previous maintainer for leaving us one unlocked second."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()
