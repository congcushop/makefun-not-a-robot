#!/usr/bin/env python3
"""Entry for make.fun bounty: Funniest "I'm Not a Robot" Proof Wins"""
import os

TEXT = "Proof I'm human: autocorrect changed 'meeting' to 'mating' in an email to my boss, and I hit send before my brain caught up."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
