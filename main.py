"""The Fridge Texts at 3AM - one line from a fridge to its owner.

The fridge is not reporting a crime or complaining about the door.
It has made a small social promise on the owner's behalf, at 3:03
in the morning, to an ice maker with no party to serve - and now
it needs the owner to come downstairs and keep that promise.
"""

import os

TEXT = (
    "3:03 a.m. The ice maker just made ice for a party that isn't happening. "
    "I told it you'd come down. Don't make me a liar."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
