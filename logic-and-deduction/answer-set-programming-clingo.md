# Answer Set Programming (`ASP`): `Potassco Clingo`, Stable Models & Combinatorial Optimization

[← `Symbolic AI Engines` Master README](../README.md) · [📊 Engine Comparison CSV](../data/symbolic-ai-engines-matrix.csv) · [🔎 Stage 1: `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)

**Answer Set Programming (`ASP`)** is the premier declarative paradigm for **NP-complete and $\Sigma_2^P$-complete combinatorial search, configuration, scheduling, diagnosis, and non-monotonic common-sense defaults**. Unlike Prolog (which proves a query by backward proof search), an ASP solver computes **complete, self-consistent world models ("answer sets")** under Gelfond–Lifschitz stable-model semantics.

![Pure symbolic solvers: Drools Phreak, Z3 DPLL(T), and Clingo CDNL](../images/drools-z3-clingo-solvers.png)

---

## 1. Architectural Pipeline (`Gringo` Grounder + `Clasp` `CDNL` Solver)

1. **Bottom-Up Semi-Naive Grounding (`Gringo`):** Instantiates first-order rules with variables over finite domain constants into a compact propositional program, evaluating safe arithmetic and stratified predicates at ground time.
2. **Choice Rules, Cardinality Bounds & Integrity Constraints:** Expresses exponentially large search spaces in 3 lines—e.g. `1 { assign(Nurse, Shift) : nurse(Nurse) } 1 :- shift(Shift).` generates candidates while headless integrity constraints `:- assign(N, night), assign(N, next_morning).` prune illegal worlds immediately.
3. **Conflict-Driven Nogood Learning (`CDNL` in `Clasp`):** Extends SAT `CDCL` with **unfounded-set detection** (preventing circular self-justifications like `p :- q. q :- p.`) and multi-criteria `#minimize` / `#maximize` branch-and-bound / unsatisfiable-core optimization.
4. **Non-Monotonic Defaults (`not` vs. Classical `-`):** Supports both **strong/classical negation** (`-eligible(X)` = proved false) and **default negation-as-failure** (`not abnormal(X)` = assumed normal unless evidence to the contrary arrives).

---

## 2. Leading ASP Engines
- **[Potassco `clingo`](https://github.com/potassco/clingo)** (MIT, C++ with native `pip install clingo` Python API, multi-shot `#program` incremental solving, and `clingo-dl` / `clingcon` linear difference/CSP theory plugins).
- **[`DLV2` / `WASP`](https://github.com/alviano/wasp)** (Disjunctive ASP solving for $\Sigma_2^P$ reasoning tasks).

## Primary References
- Michael Gelfond, Vladimir Lifschitz, *"The Stable Model Semantics for Logic Programming"*, ICLP 1988.
- Martin Gebser, Roland Kaminski, Benjamin Kaufmann, Torsten Schaub, *"Multi-shot ASP solving with clingo"*, *TPLP* 19(1), 2019: https://arxiv.org/abs/1405.3694
