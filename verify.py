#!/usr/bin/env python3
"""Verify the NEWS-IMAGE-06 entry: PNG magic bytes, size <= 1 MiB,
dimensions 1024x1024, and main.ts producing byte-identical output twice."""
import os
import struct
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PNG = os.path.join(HERE, "entry.png")


def check_png():
    data = open(PNG, "rb").read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "bad PNG magic bytes"
    assert len(data) <= 1048576, f"too big: {len(data)} bytes"
    w, h = struct.unpack(">II", data[16:24])
    assert (w, h) == (1024, 1024), f"wrong size: {w}x{h}"
    print(f"PNG OK: {len(data)} bytes, {w}x{h}")


def check_runs():
    outs = []
    for i in range(2):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            r = subprocess.run(["node", "main.ts"], cwd=HERE, env=env,
                               capture_output=True, text=True)
            assert r.returncode == 0, f"run {i} failed: {r.stderr}"
            outs.append(open(os.path.join(tmp, "entry.png"), "rb").read())
    assert outs[0] == outs[1], "two runs differ"
    assert outs[0] == open(PNG, "rb").read(), "run output != entry.png"
    print("main.ts OK: 2 runs, exit 0, byte-identical")


if __name__ == "__main__":
    check_png()
    check_runs()
    print("VERIFY OK")
    sys.exit(0)
