# Prolog, Robinson Unification & Tabled `SLG` Resolution: `SWI-Prolog`, `Scryer`, and `CHR`

[← `Symbolic AI Engines` Master README](../README.md) · [📊 Engine Comparison CSV](../data/symbolic-ai-engines-matrix.csv) · [🔎 Stage 1: `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)

Whereas [Datalog](datalog-and-deductive-databases.md) forbids compound function symbols to guarantee bottom-up polynomial termination, **Prolog** embraces full **first-order Horn clauses with nested recursive terms (`f(g(X), Y)`), Robinson unification, top-down goal-directed `SLD` resolution, Definite Clause Grammars (`DCGs`), and Constraint Logic Programming (`CLP(FD)`, `CLP(Q)`, `CHR`)**.

---

## 1. Core Algorithmic Mechanics

1. **Syntactic Unification (Robinson 1965 / Martelli–Montanari):** Computes the Most General Unifier (`MGU`) $\sigma$ between compound terms in near-linear time, binding logic variables bidirectionally so a single relation `append(Xs, Ys, Zs)` both concatenates lists and enumerates splits.
2. **Goal-Directed `SLD` Backtracking vs. `SLG` Tabling (`XSB` / `SWI-Prolog`):** Classic depth-first `SLD` search only explores subgoals relevant to the query—avoiding full database materialization—while modern **`table/1` (`SLG` resolution)** memoizes subgoals to prevent infinite left-recursion and handle well-founded negation cleanly.
3. **Constraint Handling Rules (`CHR`) & `CLP(FD)`/`CLP(Q)`:** Embeds exact finite-domain propagation and rational linear arithmetic (`CLP(Q)`, exact arbitrary-precision fractions with zero IEEE-754 float rounding!) directly inside Prolog predicates.

---

## 2. Modern Open-Source Prolog Engines

| Engine | Implementation | Highlights | License / Repo |
| :--- | :--- | :--- | :--- |
| **[SWI-Prolog](https://github.com/SWI-Prolog/swipl-devel)** | Battle-tested C VM + `SLG` incremental tabling, `CLP(FD)`/`CLP(Q)`, RDF triple store, Python (`janus-swi`) & JVM (`JPL`) bridges | Richest ecosystem; native bidirectional Python-Prolog zero-copy `Janus` interface | BSD-2 |
| **[Scryer Prolog](https://github.com/mthom/scryer-prolog)** | Modern ISO-compliant **Rust** Warren Abstract Machine (`WAM`) | Clean native string representation as char lists, `CLP(B)`/`CLP(Z)`, fast memory safety | BSD-3 |
| **[Trealla Prolog](https://github.com/trealla-prolog/trealla)** | Compact ANSI C interpreter + WebAssembly (`WASI`) target |Tiny footprint (`< 1 MB`) ideal for browser/edge sandboxes | MIT |

---

## 3. Reference ISO Prolog with Tabling & Exact Rational Constraints (`SWI-Prolog`)

```prolog
:- use_module(library(clpq)).
:- table reachable_facility/2.

reachable_facility(A, B) :- transport_link(A, B).
reachable_facility(A, C) :- reachable_facility(A, B), transport_link(B, C). % Safe via SLG tabling!

valid_dosing_split(MorningMg, EveningMg, MaxDailyMg) :-
    { MorningMg >= 0, EveningMg >= 0,
      MorningMg + EveningMg =< MaxDailyMg,
      MorningMg =:= 2 * EveningMg }.
```

## Primary References
- J. A. Robinson, *"A Machine-Oriented Logic Based on the Resolution Principle"*, *JACM* 12(1), 1965.
- Terrance Swift, David S. Warren, *"XSB: Extending Prolog with Tabled Logic Programming"*, *TPLP* 12(1–2), 2012.
- SWI-Prolog & `Janus` Python Bridge Documentation: https://www.swi-prolog.org/
