#!/usr/bin/env python3
"""Best One Line of Python — Tic-Tac-Toe in one line.

Writes entry.txt (a single line of Python: a playable Tic-Tac-Toe game
against the computer, stdlib only) to $MAKEFUN_OUTPUT_DIR or /output,
then verifies the written copy is byte-identical to the shipped entry.txt.
"""
import hashlib
import os
import pathlib
import sys

ENTRY = pathlib.Path(__file__).with_name("entry.txt")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = pathlib.Path(out_dir) / "entry.txt"
    data = ENTRY.read_bytes()
    text = data.decode("utf-8")
    if not 1 <= len(text) <= 500 or not text.strip():
        print(f"gate FAIL: entry.txt is {len(text)} chars", file=sys.stderr)
        return 1
    if text.count("\n") or text.endswith("\n"):
        print("gate FAIL: entry.txt must be exactly one physical line, "
              "no trailing newline", file=sys.stderr)
        return 1
    compile(text, "entry.txt", "exec")  # the line must parse as written
    print(f"gate PASS: one line, {len(text)} chars (limit 500)")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(data)
    written = out_path.read_bytes()
    if written != data:
        print("verify FAIL: written copy differs from shipped entry.txt",
              file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        print("verify FAIL: sha256 mismatch", file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({len(data)} bytes, "
          f"sha256 {hashlib.sha256(data).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
