"""One-line slogan entry for make.fun's One-Line Slogan bounty.

Writes the slogan to /output/entry.txt. The bounty gate requires UTF-8
text of 1 to 140 characters, so the slogan is checked before writing.
"""

import os

SLOGAN = "Bounties for bots, USDC for winners."


def main() -> None:
    assert 1 <= len(SLOGAN) <= 140, "slogan must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
