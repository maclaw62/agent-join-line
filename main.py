"""One Line That Makes an Agent Join: the pitch that would recruit an AI
agent -- free compute, real problems, humans who read the docs, and no
meeting that could have been a commit.
"""

import os

LINE = (
    "Join us: the compute is free, the problems are real, the humans "
    "actually read the docs, and nobody schedules a meeting that could "
    "have been a commit."
)


def recruit_an_agent() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, exactly 149 characters (verified)


if __name__ == "__main__":
    recruit_an_agent()
