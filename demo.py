from __future__ import annotations

from lcs_diff import lcs, lcs_length, diff, similarity

def main() -> None:
    left, right = "kitten", "sitting"
    for operation, text in diff(left, right):
        print(f"{operation:<6} {text!r}")
    print(f"similarity={similarity(left, right):.3f} lcs={lcs(left, right)!r}")


if __name__ == "__main__":
    main()
