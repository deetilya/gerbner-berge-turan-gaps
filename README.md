# Prescribed gaps in non-degenerate Berge–Turán problems

**Raditya Muhyidin Wijaya** · Independent Researcher · [ORCID 0009-0000-7625-6596](https://orcid.org/0009-0000-7625-6596)  
30 December 2026 · Preprint & Lean 4 Verification Release (`v1.0`)

[Read the paper](paper/manuscript.pdf) · [Standalone TeX](paper/manuscript.tex) · [Lean proof](lean/GerbnerBergeTuran.lean) · [Verification record](code/verification_log.txt) · [Checksums](SHA256SUMS)

For every fixed pair of integers $r\ge6$ and $d\ge1$, there is a fixed graph $F$ with $\chi(F)=r+1$ such that, for all sufficiently large $n$,

$$
\operatorname{ex}_r(n,\mathrm{Berge}\text{-}F)
=\operatorname{ex}(n,K_r,F)+d.
$$

This disproves [Dániel Gerbner’s Conjecture 1.2](https://real.mtak.hu/191882/1/s00373-024-02757-w.pdf#page=2). The exact red–blue maximum agrees with the hypergraph maximum. Sharing selected parts of the construction gives $O_r(d^2)$ vertices. For every sufficiently large $m$, padding with isolates gives an $m$-vertex forbidden graph with eventual gap $\Omega_r(\sqrt m)$. The threshold in $n$ may depend on $m$. The proof does not settle uniformity five.

## Reading guide

- **Theorem 1.1** uses eleven tests. At $r=6$ the fixed forbidden graph has 34,613 vertices and 4,827,023 edges. Equation (2) gives the direct disproof verified in Lean.
- **Theorem 1.2 and Corollary 1.3** use a different list of tests for the prescribed gap. Even at $r=6,d=1$ this second graph differs from the first. Before shortening it has 34,613 vertices and 4,827,028 edges.
- **Sections 2–4** encode the tests in one graph and count cliques through internal edges. **Sections 5–6** recover the exact restrictions, prove the upper bound and insert the extra hyperedges. **Section 7** quantifies the loss in a local comparison. **Section 8 and Table 1** describe the formal proof and locate 40 declarations.
- The local [tar archive](arxiv/gerbner-berge-turan-gaps-arxiv.tar.gz) and [ZIP](arxiv/gerbner-berge-turan-gaps-arxiv.zip) each contain just `manuscript.tex` at the root, including the bibliography. The archives exclude the supplement and private notes. No deposit or peer review is implied.

## Mathematical credit

Matt Gaiser (`@MattGaiser`, 26 December 2026, 22:13 and 22:45 UTC) gave the balanced three-class split, the exceptional triple, the extra hyperedge and both possible missing-pair representatives, the normalized value $(k+3)/8$ and the threshold $k\ge6$. He also identified the difficulty in keeping internal edges under universal replacement. The paper supplies a fixed forbidden graph forcing the configuration at a clique maximum, proves the exact upper bound and extends the construction to prescribed gaps and the order bound. The supplement formalizes the direct disproof.

The public Hall reduction by `@perturbedmuffin` separated boundedness of the red edge set from the effect of those edges on the optimum. The formalization reuses the stability proof by `@longvvy` with attribution preserved. The matching inequality and clique stability theorem have their original mathematical credits in the paper.

## Formal scope and dependencies

[The verification excerpt](lean/lean_audit.log) records acceptance of `OMA.disproof` under Lean 4.33.1 with exactly `[propext, Classical.choice, Quot.sound]`. The supplied proof is byte-preserved, with 6,027 LF-terminated lines and 304,672 UTF-8 bytes.

```text
SHA-256  be455e1349ff5aca442cb9080a4cc0843aa1c87e52d0b27de70ae6977f1eeaa6
```

`G6.chi_eq` gives chromatic number seven. For all sufficiently large $s$, `G6.strictly_more` proves a gap **at least one** for the first graph in uniformity six at $n=48s+3$. This unbounded sequence refutes eventual equality. The exact upper bound, all sufficiently large orders, the general theorem and the vertex-order estimate are proved mathematically in the paper. The packaging checks validated the saved verdict, proof bytes and concordance. Lean was not rerun.

The proof imports Mathlib and the separately maintained problem interface `OMAStatements.S_arxiv_2301_01137`. The private literature record at the package root provides the pinned source link and digest. The interface is an external dependency. The conjecture declaration has a placeholder body. Only the type is used by the disproof, whose recorded axioms exclude placeholder axioms.

For an independent recheck in a prepared Lean 4.33.1 project, place the problem interface at `OMAStatements/S_arxiv_2301_01137.lean` and the proof at the project root. With Mathlib available and that root on `LEAN_PATH`, the compilation commands are

```text
lake env lean -o OMAStatements/S_arxiv_2301_01137.olean OMAStatements/S_arxiv_2301_01137.lean
lake env lean -o GerbnerBergeTuran.olean GerbnerBergeTuran.lean
```

A separate `Check.lean` can then be checked with `lake env lean Check.lean`.

```lean
import GerbnerBergeTuran
example : ¬ (type_of% @OMA.S_arxiv_2301_01137.main) := OMA.disproof
#print axioms OMA.disproof
```

## Replay the checks

From the package root use Python 3.10 or newer with assertions enabled. All five scripts use only the standard library. They reject optimized execution.

```text
python -B code/verify_one.py
python -B code/verify_gaps.py
python -B code/verify_obstructions.py
python -B code/verify_profiles.py
python -B code/verify_concordance.py
```

The first two scripts represent independent blocks by weighted vertices, test selector choices and lifts, and check the second coefficient using rational arithmetic. The second also checks the shared paths, splits and extra-edge projections. The third independently reconstructs the six-uniform tests with a different valid default colouring, checks all 7,843 allocations of exceptional positions up to symmetry, rules out each of 144 possible selector assignments in six colours, verifies a seven-colouring and tests small matchings. The fourth exhausts binary and half-integral profiles for $r=5,6$. The final script checks the proof hash and all qualified declaration names and start lines in the manuscript. The finite examples neither determine an order threshold nor replace the mathematical proof.

## Rebuild the PDF

Run from the package root with Tectonic 0.17.0 on the search path. For either archive, extract into an empty directory and run the last two commands there.

```powershell
Set-Location paper
$env:SOURCE_DATE_EPOCH = '1798588800'
tectonic --keep-logs -Z deterministic-mode manuscript.tex
```

All three builds reproduced the same PDF bytes with the same TeX resources. The build used a temporary empty Fontconfig configuration. Different fonts or TeX resources may change the digest. The 7-bit ASCII source uses `amsart`, an inline bibliography and a conditional hyperref driver for XeTeX and pdfLaTeX. The recorded builds used Tectonic. The [TeX log](paper/manuscript.log) is retained.

`SHA256SUMS` covers all other files, including the verification log. Run `sha256sum -c SHA256SUMS` from the package root with a compatible checksum utility.

## Disclosure of AI assistance

OpenAI Codex and Google Antigravity assisted with mathematical development, formalization, computational checks and manuscript preparation. Raditya Muhyidin Wijaya takes full responsibility for the arguments, code, references and conclusions.
