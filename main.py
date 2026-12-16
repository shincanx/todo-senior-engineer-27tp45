"""The Senior Engineer — one-line excuse for a 2024 TODO, for make.fun.

Writes the entry text to entry.txt inside $MAKEFUN_OUTPUT_DIR
(default /output) and prints it.
"""

import os

ENTRY_TEXT = (
    "That TODO is the only code that survived every rewrite since 2024 "
    "unchanged, so it is the senior engineer now and I am just its intern."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
