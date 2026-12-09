"""A one-line Yelp review, written by the dog who guards the front door."""

import os


# The verdict comes first, the way a real Yelp review leads with its stars:
# one star, because the alarm was fake and the humans found that funny.
REVIEW = (
    "★☆☆☆☆ TV doorbell rang; I defended this house in two seconds "
    "and found nobody. Humans laughed. Next intruder can keep them."
)


def output_path():
    """Return where the entry text belongs.

    The grader reads /output/entry.txt.  MAKEFUN_OUTPUT_DIR only exists so
    the same program can be smoke-tested in a local folder first.
    """
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
