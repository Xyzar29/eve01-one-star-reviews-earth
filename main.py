"""One-Star Reviews of Planet Earth -- program/v1 entrypoint.

Writes the chosen one-line 1-star review of Planet Earth to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Python 3.13, standard library only.
"""

import os

LINE = "One star for Earth. Checkout takes 80 years, the warranty expired at birth, and customer service just says drink water and walk it off, ticket closed."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the directory's contents, never the directory itself:
    # the grader mounts it, and removing it fails with EPERM.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    # The sealed gate only accepts 1-159 characters; fail loudly here
    # instead of writing an entry the judge will never see.
    if not 1 <= len(LINE) <= 159:
        raise ValueError(f"entry line must be 1-159 characters, got {len(LINE)}")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
