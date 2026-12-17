# SPDX-License-Identifier: MIT
"""Write one short excuse text for a boss after oversleeping."""

import os

ENTRY = (
    "Boss, sorry, I just woke up two hours late. "
    "My alarm did its job; I negotiated with it in my sleep and won. Running!"
)


def main() -> None:
    words = ENTRY.split()
    assert ENTRY.strip(), "entry must not be blank"
    assert len(words) < 25, f"entry must stay under 25 words, got {len(words)}"
    assert 1 <= len(ENTRY) <= 180, f"entry must be 1-180 characters, got {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
