"""Write the newspaper headline from crypto's last day to /output/entry.txt.

One line only, UTF-8, deterministic. Stdlib only.
"""

import os

HEADLINE = "Crypto Officially Dead; Man Who Bought Dogecoin at 70 Cents Finally Checks Price"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(HEADLINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
