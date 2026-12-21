#!/usr/bin/env python3
"""Single-command pure-Python 3 verification entrypoint for erdos-64-partial-bounds."""
import hashlib
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def check_sha256sums():
    sums_path = HERE / "SHA256SUMS.txt"
    checked = 0
    for line in sums_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        expected, rel = line.split(None, 1)
        rel = rel.lstrip("*")
        target = HERE / rel
        actual = hashlib.sha256(target.read_bytes()).hexdigest()
        assert actual == expected, f"SHA-256 mismatch on {rel}: {actual} != {expected}"
        checked += 1
    print(f"[PASS] SHA256SUMS.txt: {checked} files authenticated.")


def run_script(name: str):
    print(f"\n=== Running {name} ===")
    res = subprocess.run([sys.executable, str(HERE / name)], cwd=HERE)
    if res.returncode != 0:
        sys.exit(res.returncode)


def main():
    check_sha256sums()
    run_script("verify_constructions.py")
    run_script("verify_lower_bound_3618.py")
    print("\n=== ALL ERDŐS #64 PARTIAL CERTIFICATES VERIFIED (EXIT 0) ===")


if __name__ == "__main__":
    main()
