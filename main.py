import os
import sys

LINE = "Your session has expired. Your work is safe, your tabs are safe, your draft is safe \u2014 you are the only thing we couldn't keep."


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
