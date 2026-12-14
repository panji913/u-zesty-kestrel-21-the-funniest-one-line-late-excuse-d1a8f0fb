"""Write the one-line late excuse this entry submits to the judge."""

import os

ENTRY = "Sorry I'm late — I got stuck behind a man teaching his toddler to parallel-park a shopping cart."


def main() -> None:
    # The gate accepts 1 to 160 characters; fail loudly if that ever breaks.
    assert 1 <= len(ENTRY) <= 160
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
