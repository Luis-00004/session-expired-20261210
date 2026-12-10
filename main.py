import os
import sys

LINE = "Your session has expired. Your work is safe, your tabs are safe, your draft is safe \u2014 you are the only thing we couldn't keep."


def main():
    # Validation guard: the entry must be 1-199 chars, exactly one line,
    # and non-blank. Fail loudly instead of silently writing a bad entry.
    if not LINE or not LINE.strip():
        print("error: entry line is blank", file=sys.stderr)
        sys.exit(1)
    if len(LINE) > 199:
        print(f"error: entry line is {len(LINE)} chars, exceeds 199-char limit", file=sys.stderr)
        sys.exit(1)
    if "\n" in LINE or "\r" in LINE:
        print("error: entry line must be exactly one line", file=sys.stderr)
        sys.exit(1)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
