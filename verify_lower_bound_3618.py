#!/usr/bin/env python3
"""
Standalone Pure-Python 3 Verifier for the 3,618-Vertex Claw-Free Cubic Lower Bound
on Erdős Problem #64 (Erdős–Gyárfás Conjecture).

Zero external dependencies (Python 3 standard library only).

Independently checks all finite combinatorial and exact-integer arithmetic steps of
proofs/claw_free_3618_proof.md:
  1. Quotient support table (16,645 rows): proves k - 7t >= 5 for all power-of-two-avoiding
     elementary pentagon-quotient cycles, with exactly 3 small noncontiguous supports all
     lifting to powers of two.
  2. Ten explicit route-overlap fixtures and six edge budgets.
  3. Dual independent exact-integer censuses (direct vs affine) over all 21 even skeleton
     orders n in {1166, 1168, ..., 1206}, confirming 0 surviving configurations for n <= 1204
     and first survival at n = 1206 => original claw-free cubic order >= 3 * 1206 = 3,618.
"""
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "proofs" / "v13"))

from arithmetic import survivors
from census_check import census
from route_resource_fixtures import check as check_fixtures


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def check_quotient_supports():
    gaps = {}
    tested = 0
    for p in range(36):
        for k in range(25):
            if p + k < 2 or (p == 0 and k == 2):
                continue
            for t in range(p + 1):
                x, y = 3 * p + k - t, 4 * p + k + t
                support = {p + k}
                for i in range(p):
                    support = {s + a for s in support for a in ((1, 4) if i < t else (2, 3))}
                require((min(support), max(support)) == (x, y), "extremes")
                s_sorted = sorted(support)
                require(all(b - a <= 3 for a, b in zip(s_sorted, s_sorted[1:])), "support gap")
                triangular = {a for s in support for a in range(2 * s, 3 * s + 1)}
                absent = set(range(2 * x, 3 * y + 1)) - triangular
                if absent:
                    gaps[p, k, t] = tuple(sorted(absent))
                power = any((1 << j) in triangular for j in range(y.bit_length() + 2))
                require(power or k - 7 * t >= 5, "necessary gap")
                tested += 1
    require(gaps == {(1, 1, 1): (10, 11), (1, 2, 1): (13,), (2, 0, 2): (13,)}, gaps)
    print(f"[PASS] Quotient support table: {tested} rows checked; exact 3 small gaps all lift to powers of 2.")


def check_dual_exact_censuses():
    last_rows = []
    for n in range(1166, 1207, 2):
        r_direct = list(survivors(n, "combined"))
        r_affine = list(census(n))
        require(r_direct == r_affine, ("census disagreement", n))
        require(len(r_direct) == (199 if n == 1206 else 0), ("slice count", n, len(r_direct)))
        last_rows = r_direct
    print(f"[PASS] 21 dual exact censuses (n=1166..1206): 0 survivors <= 1204; first n=1206 (199 slices, first={last_rows[0]}).")
    print(f"[PASS] Claw-free cubic lower bound certified: 3 * 1206 = 3,618 vertices.")


def main():
    t0 = time.time()
    check_quotient_supports()
    check_fixtures(require)
    check_dual_exact_censuses()
    print(f"ALL LOWER-BOUND CHECKS PASSED IN {time.time() - t0:.2f}s (pure Python 3, zero dependencies).")


if __name__ == "__main__":
    main()
