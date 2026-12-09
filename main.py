# SPDX-License-Identifier: MIT
"""Write the dog's one-line Yelp review to the entry output file."""

import os

REVIEW = (
    "\u2605\u2605\u2605\u2605\u2605 The mud puddle by the gate: cold on my "
    "belly, rich with yesterday's smells, and it turned my white paws "
    "properly brown \u2014 five stars; the bath afterward was a separate "
    "business."
)


def output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    # Gate guard: one line, 1-200 characters, never only whitespace.
    assert "\n" not in REVIEW and 1 <= len(REVIEW) <= 200 and REVIEW.strip()
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
