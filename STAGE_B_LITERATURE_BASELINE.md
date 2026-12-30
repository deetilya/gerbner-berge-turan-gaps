# Literature baseline for prescribed Berge–Turán gaps

Private bibliographic record · 30 December 2026  
Raditya Muhyidin Wijaya · Independent Researcher · [ORCID 0009-0000-7625-6596](https://orcid.org/0009-0000-7625-6596)

## The question being compared

Fix a finite simple graph $F$ and an integer $3\le r<\chi(F)$ before letting $n$ grow. Compare the number of hyperedges in a largest simple $r$-uniform Berge-$F$-free family with the maximum number of $r$-cliques in an $F$-free graph of the same order. Both notions of copy preserve required edges only. A Berge copy uses distinct representative hyperedges. A complete shadow need not supply distinct representatives. This is the reason that the two candidate pairs in one added hyperedge matter.

## Primary texts

| Source | What was checked | Consequence for this paper |
|---|---|---|
| Dániel Gerbner, [On Non-degenerate Berge–Turán Problems](https://doi.org/10.1007/s00373-024-02757-w), *Graphs and Combinatorics* **40** (2024), article 37, 9 pp. [Published PDF, p. 2](https://real.mtak.hu/191882/1/s00373-024-02757-w.pdf#page=2) and [preprint, 3 January 2023](https://arxiv.org/abs/2301.01137) | The publisher text on pp. 1–2 fixes the conventions and gives Lemma 1.1, Conjecture 1.2 and Theorem 1.3. The journal masthead and DOI record agree. The numbered conjecture uses $k$ for uniformity. | The target is eventual equality. The additive bound is for fixed $F,k$. Realizing every fixed $d$ by varying $F$ is consistent with that bound. |
| [Gerbner, pp. 3–4](https://real.mtak.hu/191882/1/s00373-024-02757-w.pdf#page=3), Theorems 1.4–1.7 and 2.1 | Equality in the colour-critical vertex case, at uniformities three and four, and for sufficiently large chromatic number at fixed uniformity. The proof of Theorem 1.7(i) uses replacement by a common neighbourhood. | Here $\chi(F)=r+1$ varies with $r\ge6$. In construction I the smallest possible colour class in an optimal colouring has size four. Lemma 4.1 adapts the replacement argument to near-maximizers. The case $r=5$ is left undecided by this construction. |
| Z. Füredi, A. Kostochka and R. Luo, [Avoiding long Berge cycles](https://doi.org/10.1016/j.jctb.2018.12.001), *J. Combin. Theory Ser. B* **137** (2019), 55–64, [Lemma 4.3](https://arxiv.org/pdf/1805.04195#page=4) | A maximum system of distinct representative pairs gives a graph controlling containment. | The representative-pair method underlies the classical coloured bound. |
| D. Gerbner, A. Methuku and C. Palmer, [General lemmas for Berge–Turán hypergraph problems](https://doi.org/10.1016/j.ejc.2020.103082), *European J. Combin.* **86** (2020), 103082, [Lemma 2 and Corollary 3](https://arxiv.org/pdf/1808.10842#page=3) | Maximum incidence matching and the red–blue upper bound. Gerbner also credits both groups in Lemma 1.1. | The new upper-bound step is the estimate on the number of edges in at most $n^2$ cliques in every near-maximizer. |
| J. Ma and Y. Qiu, [Some sharp results on the generalized Turán numbers](https://doi.org/10.1016/j.ejc.2019.103026), *European J. Combin.* **84** (2020), 103026, [preprint Theorem 1.4, p. 2](https://arxiv.org/pdf/1802.01091#page=2) | The stability threshold is the clique count of the balanced Turán graph minus $o(n^r)$ when the counted clique has order $r$ and the forbidden chromatic number is $r+1$. | The balanced graph is admissible and $n^2=o(n^r)$. This gives the starting partition. The term of order $n^{r-1}$ needs a further comparison. |

The four journal references in the manuscript were checked against the DOI registration records. The Ma–Qiu journal volume is dated 2020. Their preprint appeared in 2018. The manuscript uses the preprint numbering for that stability theorem.

## Public contributions and scope

- Matt Gaiser (`@MattGaiser`), [public problem notes](https://lefttosolve.com/p/arxiv-2301.01137/agent.txt), 26 December 2026, 22:13 UTC. The balanced split in three parts, the exceptional vertices $u,v,w$, the pair $vw$, the extra hyperedge, the two possible missing pairs $uv,uw$, the $k-3$ remaining classes, the normalized link $(k+3)/8$ and the threshold $k\ge6$ all appear there. The 22:45 UTC entry gives a leading link bound and an obstruction to retaining internal edges during universal replacement. The notes explicitly leave extremality for a fixed forbidden graph unresolved. The dated entries were inspected in the saved record and their timestamps were visible in the live record. The endpoint is dynamic and subsequent responses omitted the history. Use the dates and handle to identify the entries.
- `@perturbedmuffin`, [public Hall reduction](https://github.com/lefttosolve2/open-math-agents/blob/e4667ef74f33b175e624f4cbc5afba29a1b8942e/reductions/arxiv-2301.01137.R1.lean#L10-L110). The two questions are existence of a coloured maximizer with bounded red count and whether a bounded red set can increase the optimum. One red edge refutes the latter. The direct Berge disproof additionally uses the injectivity of the hyperedge assignment. The supplied disproof does not import this reduction.
- `@longvvy`, [public stability development](https://github.com/lefttosolve2/open-math-agents/blob/e4667ef74f33b175e624f4cbc5afba29a1b8942e/proofs/arxiv-2301.01137.R1.H1.lean#L3773). The formalization retains the stability code and credit. In the distributed proof the stability theorem begins at line 2891. The mathematical text uses Ma–Qiu directly.

The new work in this manuscript forces the configuration at an actual maximum by one finite forbidden graph, gives the exact upper bound, realizes each prescribed gap with a different family, proves the quadratic bound on forbidden graph order, and supplies a Lean disproof for the first graph at uniformity six. The comparison host alone is only a lower bound. The two different final lists of tests must be kept distinct even for $d=1$.

## Related directions checked

- Gerbner, [Counting multiple graphs in generalized Turán problems, Proposition 1.5](https://arxiv.org/pdf/2007.11645#page=4), obtains an $o(n^2)$ error and notes the later $O(1)$ improvement. Both leave a nonzero constant gap possible.
- Gerbner, [On non-degenerate Turán problems for expansions, concluding remarks](https://arxiv.org/pdf/2309.01857#page=9), distinguishes expansion and Berge extremal numbers. Expansion forbids a more specific pattern of auxiliary vertices. That comparison does not determine the difference studied here.
- X. Zhao, X. Cheng and D. Gerbner, [Generalized Turán problems for Berge hypergraphs, pp. 3–4](https://arxiv.org/pdf/2604.18217#page=3), compares higher-order clique counts with Berge extremal numbers. The chromatic-number discussion gives asymptotics and special exact cases.

Searches on 30 December 2026 used the title and identifier, “Gerbner Conjecture 1.2 Berge-F”, “non-degenerate Berge Turán equality”, “generalized Turán clique additive gap”, and variants with “chromatic number”, “counterexample”, “disproof” and “2026”. The sources checked did not yield an earlier exact prescribed-gap theorem. Dynamic records, recent results, inaccessible material and indexing delays limit this comparison. This assessment does not establish priority or journal review.

## Formal statement and reproducibility

The [pinned problem interface](https://github.com/lefttosolve2/open-math-agents/blob/e4667ef74f33b175e624f4cbc5afba29a1b8942e/statements/arxiv-2301.01137.lean) matches the supplied reference byte for byte. The SHA-256 is `219c7d6c0d9228d0c0ffd5d2a93f470917e3545ba67db674302aac8e2b61ef10`. In a prepared project this external module is named `OMAStatements.S_arxiv_2301_01137`. The local Lean 4.33.1 dependency manifest identifies [Mathlib revision 0df444a3](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474). The saved verdict identifies the Lean build and the statement revision separately.

The formal target puts the threshold after the graph and uniformity quantifiers. The negation follows from the fixed seven-chromatic witness and $C_6(48s+3,F)+1\le\operatorname{br}_6(48s+3,F)$ for all sufficiently large $s$. The proof does not assert the exact gap, the extension to general uniformities or the order bound. Table 1 and the [verification log](code/verification_log.txt) distinguish these scopes. No Lean execution was performed during packaging.
