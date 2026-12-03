"""Local check: run main.py twice into temp dirs and verify the gate.

The entry must be UTF-8, 1-200 chars, not only whitespace, one line,
and byte-identical across runs.
"""

import hashlib
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PY = os.environ.get(
    "PY", os.path.expanduser("~/workspace/makefun/python3.13/python/bin/python3.13")
)


def run_once():
    tmp = tempfile.mkdtemp()
    env = dict(os.environ, OUTPUT_DIR=tmp)
    subprocess.run([PY, os.path.join(HERE, "main.py")], check=True, env=env)
    with open(os.path.join(tmp, "entry.txt"), "rb") as f:
        return f.read()


def main() -> None:
    first = run_once()
    second = run_once()
    assert first == second, "not deterministic"
    text = first.decode("utf-8")
    assert 1 <= len(text) <= 200, f"length {len(text)} out of range"
    assert text.strip(), "only whitespace"
    assert "\n" not in text, "not a single line"
    print(f"OK: {len(text)} chars, {len(first)} bytes, sha256 "
          f"{hashlib.sha256(first).hexdigest()}")
    print(text)


if __name__ == "__main__":
    main()
