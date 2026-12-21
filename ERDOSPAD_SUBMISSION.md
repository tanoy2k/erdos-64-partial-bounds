# Submission Text for https://erdosproblemaday.com/submit (Erdős Problem #64 — PARTIAL)

> **Before pasting:** Replace `<ZENODO_DOI_URL>` and `<GITHUB_REPO_URL>` once you publish release `v1.0.0` on GitHub and mint the Zenodo DOI.

---

**Problem:** #64 (Erdős–Gyárfás Conjecture: power-of-two cycles in graphs with $\delta(G) \ge 3$)
**Claim Type:** `PARTIAL` (Verified finite constructive bounds & cubic subclass lower bounds; the full conjecture remains **OPEN**)
**Repository / Archive:** `<ZENODO_DOI_URL>` · `<GITHUB_REPO_URL>`

### Summary of Results

We report two classes of independently verified partial results on Erdős Problem #64, packaged as zero-dependency pure Python 3 certificates (`python3 verify_all.py`, exit 0):

1. **Improved finite constructive records avoiding $\{C_4, C_8, C_{16}, C_{32}, C_{64}\}$** (improving the `8,671` general and `8,716` cubic benchmarks archived in Zenodo `10.5281/zenodo.24640784`):
   - **Minimum degree $\delta(G) \ge 3$:** **`8,599` vertices, `12,928` edges** (`{3: 8540, 4: 59}`, **`-72` vertices**), SHA-256 `45af82ca766f88f04cad84c376f1564dafac351b469a7fa5fd2c68975a238a90`.
   - **Pure cubic ($3$-regular):** **`8,708` vertices, `13,062` edges** (**`-8` vertices**), SHA-256 `8f30e8faf6cfc83ade274bc3a7362e31ec13a322393d13851d3f9ade79506fc3`.
   - **Independent raw-graph verification (`verify_constructions.py`):** Deletes all 930 joining edges to recover 620 internal blocks of order $\le 15$, enumerates the complete binary cycle space of every internal block via spanning-tree fundamental cycles (`C4 = 0`, `C8 = 0`), and deletes each joining edge one by one in the full raw graph using unweighted BFS to prove every crossing cycle has length $\ge 65$. Also includes a distinct rejected 8,708-vertex cubic negative control with an explicit `C64`.
   - **Epistemic honesty:** Both positive constructions contain explicit verified `C128` cycles (included in `certificates/c128_witnesses.json` and checked by `verify_constructions.py`), proving neither settles the full conjecture.

2. **Strengthened cubic subclass lower bounds** (for any finite simple cubic graph avoiding all power-of-two cycle lengths):
   - **0 induced-claw centers (claw-free cubic):** **`>= 3,618` vertices** (skeleton order $\ge 1,206$, improving the prior 114-vertex bound by 31.7×). Finite quotient support table (16,645 rows), route-overlap fixtures, and dual exact-integer censuses (`n = 1166..1206`) are independently checked in `verify_lower_bound_3618.py`; full analytic proof in `proofs/claw_free_3618_proof.md`.
   - **1 induced-claw center:** **`>= 3,430` vertices** (`proofs/punctured_1claw_3430_proof.md`).
   - **2 induced-claw centers (without assuming connectivity):** **`>= 3,356` vertices** (`proofs/punctured_2claw_3356_proof.md`).

### Independent Reproduction (Pure Python 3, Zero External Packages)
```bash
python3 verify_all.py
```
Verifies `SHA256SUMS.txt`, runs `verify_constructions.py` (raw-graph BFS + internal binary cycle space + negative control + `C128` witnesses), and runs `verify_lower_bound_3618.py`, exiting `0` in ~10 seconds on a standard laptop.

### AI & Tools Attribution (Required)
- **Human author & verification:** Fabio Italiano directed the target selection, search strategy, fail-closed verification rules, and independently executed all standalone Python 3 verifiers.
- **AI models used:** `gpt-6.3-astra` (search coordination and live adversarial refereeing, which also discovered the explicit `C128` cycles in both positive constructions) and `gpt-6.2-sol` (computational search and proof drafting).
- **Verification independence:** All published certificates and scripts run deterministically in pure Python 3 without any AI model or external library.
