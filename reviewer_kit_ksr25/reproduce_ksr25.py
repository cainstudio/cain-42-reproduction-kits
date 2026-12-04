#!/usr/bin/env python3
"""KSR-25 clean-copy reviewer harness (stdlib only)."""
from __future__ import annotations
import hashlib, json, os, shutil, subprocess, sys, tempfile

EXPECTED_MERKLE = "dbb7d181ab9fc9a74dabf654baee98f50a6e16b2b91d516e2d917d5357f881a5"

def merkle(files):
    layer = [hashlib.sha256(b"\x00" + f"{k}:{v}".encode()).digest() for k, v in sorted(files.items())]
    while len(layer) > 1:
        nxt = []
        for i in range(0, len(layer), 2):
            nxt.append(hashlib.sha256(b"\x01" + layer[i] + layer[i + 1]).digest() if i + 1 < len(layer) else layer[i])
        layer = nxt
    return layer[0].hex()

def main() -> int:
    if len(sys.argv) != 2:
        print("usage: reproduce_ksr25.py <bundle_dir>"); return 2
    src = os.path.abspath(sys.argv[1])
    if not os.path.isdir(src):
        print("not a directory"); return 2
    with tempfile.TemporaryDirectory() as td:
        dst = os.path.join(td, "bundle"); shutil.copytree(src, dst)
        man = json.load(open(os.path.join(dst, "MANIFEST.json")))
        root = merkle(man["files"])
        print("merkle", root, "expected", EXPECTED_MERKLE)
        if root != EXPECTED_MERKLE:
            print("MERKLE MISMATCH"); return 1
        ver = os.path.join(dst, "verify_ksr25_offline.py")
        r = subprocess.run([sys.executable, "-I", ver, dst], capture_output=True, text=True)
        print(r.stdout.strip().splitlines()[-1] if r.stdout else r.stderr[-300:])
        if r.returncode != 0:
            print("VERIFIER FAILED"); return 1
    print("KSR25 BUNDLE OK")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
