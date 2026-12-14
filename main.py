"""Every drawer holds a small exile waiting for amnesty.

This tiny holiday gives the lone sock a public pardon, an
unlikely partner, and a formal debut where nobody can pretend
not to notice the celebration.
"""

import os

LINE = "Second-Sock Amnesty Day: free the lone sock from your drawer, pair it with its worst enemy, and wear them both to Monday's 9 a.m. meeting."


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    # Amnesty only counts if the mismatched pair shows up in public.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
