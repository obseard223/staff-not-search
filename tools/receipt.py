#!/usr/bin/env python3
"""Print a receipt line (path | bytes | sha256) for every file under a folder.
Usage: python3 tools/receipt.py <folder>
"""
import hashlib, os, sys

def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    for dirpath, _dirs, files in os.walk(root):
        for name in sorted(files):
            p = os.path.join(dirpath, name)
            data = open(p, "rb").read()
            print(f"{p} | {len(data)} | {hashlib.sha256(data).hexdigest()}")

if __name__ == "__main__":
    main()
