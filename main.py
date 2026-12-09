"""Write the "I'm Not a Robot" proof line to the output directory.

The entry text lives in entry.txt next to this file. This program reads it,
checks the competition gate — exactly one sentence, 25 words at most — and
writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The output file is written directly with open() and chmodded to 0644, so the
grader can always read it. No temporary files, no network, stdlib only.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> int:
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    text = data.decode("utf-8")
    line = text.strip()
    if not line:
        print("entry.txt is empty", file=sys.stderr)
        return 1
    words = line.split()
    if len(words) > 25:
        print(f"entry is {len(words)} words; gate needs at most 25", file=sys.stderr)
        return 1
    bad = [c for c in line if ord(c) < 32 and c not in ("\n", "\t")]
    if bad:
        print(f"entry holds {len(bad)} control character(s)", file=sys.stderr)
        return 1
    if line.count(".") != 1 or not line.endswith("."):
        print("entry must be exactly one sentence ending in a period", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(out, 0o644)
    mode = os.stat(out).st_mode & 0o777
    if mode != 0o644:
        print(f"output mode is {oct(mode)}; expected 0o644", file=sys.stderr)
        return 1
    with open(out, "r", encoding="utf-8") as fh:
        if fh.read().strip() != line:
            print("output read-back does not match entry.txt", file=sys.stderr)
            return 1
    print(f"wrote {out} ({len(words)} words, one sentence)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
