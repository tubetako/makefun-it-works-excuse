"""Write the entry line to /output/entry.txt for the make.fun grader.

One line, at most 200 characters: the excuse a developer gives
right after "it works on my machine" when production disagrees,
specific enough to sound confessed rather than invented.
"""

import os

LINE = (
    "It works on my machine, where the cache is warm, the timezone is "
    "forgiving, and nobody has ever clicked the button twice."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
