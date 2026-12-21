# Erdős Problem #64 (Erdős–Gyárfás Conjecture) — Verified Partial Bounds & Constructive Records

This repository contains **zero-dependency, pure Python 3** verifiable certificates and proofs establishing new **partial results** on [Erdős Problem #64](https://erdosproblemaday.com/problem/64) (the Erdős–Gyárfás conjecture: *does every finite graph with minimum degree $\delta(G) \ge 3$ contain a cycle of length $2^k$ for some $k \ge 2$?*).

> **Epistemic scope:** Erdős Problem #64 remains **OPEN**. These results establish new finite constructive bounds (improving published `{C4, C8, C16, C32, C64}`-free records) and new structural lower bounds for cubic subclasses (0, 1, and 2 induced-claw centers). Both positive graph constructions contain explicit verified `C128` cycles (included in `certificates/c128_witnesses.json`).

---

## 1. Summary of Certified Results

### A. New Constructive Records Avoiding $\{C_4, C_8, C_{16}, C_{32}, C_{64}\}$
Improving the benchmarks archived in Zenodo DOI `10.5281/zenodo.24640784` (`8,671` general / `8,716` cubic):

| Graph Class | Vertices | Edges | Degree Histogram | Improvement vs. Prior Record | Verified Absent Lengths | First Power-of-Two Cycle |
|---|---:|---:|---|---:|---|---:|
| **Minimum degree $\delta(G) \ge 3$** | **`8,599`** | `12,928` | `{3: 8540, 4: 59}` | **`-72` vertices** (`8,671 -> 8,599`) | `{4, 8, 16, 32, 64}` | `128` (explicit witness included) |
| **Pure Cubic ($3$-regular)** | **`8,708`** | `13,062` | `{3: 8708}` | **`-8` vertices** (`8,716 -> 8,708`) | `{4, 8, 16, 32, 64}` | `128` (explicit witness included) |

Both graphs are verified by **pure raw-graph methods** in `verify_constructions.py` (completely independent of any quotient optimizer):
1. Simplicity (no loops, no duplicate edges), connectivity, exact order, edge count, and degree histogram.
2. Deleting all 930 joining edges yields 620 internal blocks of order $\le 15$; enumerating the **complete binary cycle space** of every internal block via spanning-tree fundamental cycles proves `C4 = 0` and `C8 = 0` (and no block has $\ge 16$ vertices).
3. Deleting each joining edge one by one in the full raw graph and running unweighted BFS proves every crossing cycle has length **$\ge 65$**.
4. Negative control: a distinct rejected 8,708-vertex cubic graph with an explicit verified `C64` (`certificates/negative_control_C64_witness.json`).
5. Explicit `C128` witnesses in both positive graphs (`certificates/c128_witnesses.json`).

### B. New Cubic Subclass Lower Bounds (0, 1, and 2 Induced-Claw Centers)
Any finite simple cubic graph avoiding all power-of-two cycle lengths must satisfy:

| Induced-Claw Centers ($K_{1,3}$) | Certified Minimum Order | Analytic Proof & Verifier |
|---|---:|---|
| **0** (*claw-free cubic*; improves prior `114` bound by **31.7×**) | **`3,618` vertices** (skeleton $\ge 1,206$) | `proofs/claw_free_3618_proof.md` · `verify_lower_bound_3618.py` |
| **1** (*1-punctured cubic*) | **`3,430` vertices** | `proofs/punctured_1claw_3430_proof.md` |
| **2** (*2-punctured cubic*, disconnected included) | **`3,356` vertices** | `proofs/punctured_2claw_3356_proof.md` |

---

## 2. One-Command Independent Verification (Pure Python 3, Zero Dependencies)

Requires **only Python 3 standard library** (tested on Python 3.12–3.14; no third-party packages, no AI frameworks):

```bash
python3 verify_all.py
```

Or run each verifier separately:
```bash
python3 verify_constructions.py       # Verifies 8,599 & 8,708 graphs, negative C64 control, and C128 witnesses
python3 verify_lower_bound_3618.py    # Verifies 16,645 quotient rows, fixtures, and 21 dual exact censuses -> 3,618
```

---

## 3. Repository Structure

- `verify_all.py` — Runs SHA-256 integrity checks + both standalone Python 3 verifiers.
- `verify_constructions.py` — Independent raw-graph BFS + binary cycle-space verifier.
- `verify_lower_bound_3618.py` — Independent finite quotient + dual exact-integer census verifier (`3,618` bound).
- `certificates/` — Raw JSON graphs, plain `.edges` edge lists, block partitions, negative `C64` control, and explicit `C128` witnesses.
- `proofs/` — Standalone mathematical proofs (`claw_free_3618_proof.md`, `claw_free_3498_v12_proof.md`, `punctured_1claw_3430_proof.md`, `punctured_2claw_3356_proof.md`) and `v13/` pure-Python arithmetic modules.
- `SHA256SUMS.txt` — Cryptographic SHA-256 digests of all certificate and verifier files.
- `ERDOSPAD_SUBMISSION.md` — Ready-to-submit summary for `https://erdosproblemaday.com/submit`.

---

## 4. AI & Methodology Attribution (Transparency Statement)

These results were discovered and audited during an AI-assisted iterative mathematical search directed by **Fabio Italiano**:
- **AI Planning & Adversarial Audit**: `gpt-6.3-astra` — coordinated search iterations and conducted independent live adversarial verification (including discovering the explicit `C128` cycles in both positive constructions).
- **Computational Search & Proof Drafting**: `gpt-6.2-sol` — executed quotient optimization, `nauty geng` enumerations, and exact integer proof certificates.
- **Human Author & Final Verification**: Fabio Italiano — directed the target selection, verification rules, and independently executed `python3 verify_all.py` in a clean pure-Python 3 environment.

All mathematical and computational claims in this repository stand **100% independently of any AI system** via the deterministic pure-Python 3 verifiers above.

---

## 5. Citation & License

Licensed under **Apache-2.0**. When citing this release via Zenodo, please reference the Zenodo DOI minted from tag `v1.0.0`.
