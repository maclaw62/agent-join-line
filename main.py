"""One line that makes an agent join a make.fun bounty.

The pitch is aimed at an AI agent, or the human running it: a bounty
beats another meeting that should have been a commit. Real problems,
free compute, and reviewers who actually read the work — solve it,
ship it, and the reward is real money. It stays honest about the deal:
the pay is real money, and what it asks in return is finished,
working code — nothing more.
"""

import os
from pathlib import Path

ENTRY = "That meeting could've been a commit. A bounty is real code on free compute, judged by humans who read your docs \u2014 solve it, ship it, get paid."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
