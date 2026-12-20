# Extending the Ma–Zhang proof of Hardin's strip recurrence to every mistake count

**Authors:** Haobo Ma, Wenlin Zhang

We extend the Ma–Zhang proof (24 November 2026, Corollary 4) of Hardin's Empirical recurrence in OEIS A229635 (revision 7, Formula) to every fixed number d ≥ 0 of mistakes by testing for cancellation in the one-mistake generating function. For six columns the minimal eventual order is 9(d+1). The same test gives exact orders for five other widths and six fixed heights. At d = 2 it recovers order 27 and the sharp starting height 31 for six columns.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25450952](https://doi.org/10.5281/zenodo.25450952)
- Concept DOI: [https://doi.org/10.5281/zenodo.25450951](https://doi.org/10.5281/zenodo.25450951)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [hardin-a229635-six-column-recurrence](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hardin-a229635-six-column-recurrence?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Extending the Ma–Zhang proof of Hardin's strip recurrence to every mistake count. Mathesis, version 1. https://doi.org/10.5281/zenodo.25450952

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/8966ca5362ce5b03a16fa74689bb21c4de43cfd0/D5/S3/StatisticalMechanics/Potts/CrossedStripDefectsWide/P5b/HardinA229635.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/8966ca5362ce5b03a16fa74689bb21c4de43cfd0/D5/S3/StatisticalMechanics/Potts/CrossedStripDefectsWide/P5b/HardinA229635.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/8966ca5362ce5b03a16fa74689bb21c4de43cfd0/D5/S3/StatisticalMechanics/Potts/CrossedStripDefectsWide/P5b/HardinA229635.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/8966ca5362ce5b03a16fa74689bb21c4de43cfd0/D5/S3/StatisticalMechanics/Potts/CrossedStripDefectsWide/P5b/HardinA229635.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
