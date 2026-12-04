"""Write the newspaper headline from crypto's last day to /output/entry.txt.

One line only, UTF-8, deterministic. Stdlib only.
"""

import os

HEADLINE = "Crypto Officially Dead; Man Who Bought Dogecoin at 70 Cents Finally Checks Price"


def main() -> None:
    if not isinstance(HEADLINE, str) or not HEADLINE.strip() or not 1 <= len(HEADLINE) <= 200:
        raise ValueError("HEADLINE must be a non-empty string of 1-200 characters")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(HEADLINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
