"""Your Game Character's One-Line Yelp Review of How You Play.

Writes one line (at most 199 characters) to /output/entry.txt: a Yelp-style
review by a video game character rating the player who controls them.
"""

import os

LINE = (
    "★☆☆☆☆ He saves before every conversation, so I've lived this "
    "breakup 17 times — and I still get dumped."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 199 characters, not only white space.
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert LINE.strip(), "line must not be only white space"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
