# Prolog, Robinson Unification & `CLP` (`5` Engines): `SWI-Prolog`, `Scryer`, `Trealla`, `Ciao` & `GNU Prolog`

[← `Symbolic AI Engines` Master README](../README.md) · [📊 `57`-Engine CSV](../data/symbolic-ai-engines-catalog.csv) · [🏭 `Who Uses Symbolic Engines?`](../adopters-and-projects/who-uses-symbolic-ai-engines.md) · [🌍 `Global AI Nations`](https://github.com/world-ai-observatory/global-ai-nations-scorecard)

Created in 1972 by **Alain Colmerauer** and **Philippe Roussel** at Aix-Marseille University ([🇫🇷 France](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/fr-france.md)) alongside **Robert Kowalski** at Edinburgh ([🇬🇧 United Kingdom](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/uk-united-kingdom.md)), **Prolog** embraces full **first-order Horn clauses with nested compound terms (`f(g(X), Y)`), Robinson unification (1965), Definite Clause Grammars (`DCGs`), `SLG` tabling, and Constraint Logic Programming (`CLP(FD)`, `CLP(Q)`, `CHR`)**.

---

## 1. Core Algorithmic Mechanics

1. **Syntactic Unification (Robinson 1965 / Martelli–Montanari):** Computes the Most General Unifier (`MGU`) $\sigma$ between arbitrary ASTs, enabling bidirectional relational predicates.
2. **`SLD` Goal-Directed Search + `SLG` Tabling (David S. Warren & Terrance Swift, `XSB`):** Explores only subgoals needed for a specific query while `table/1` memoizes intermediate calls to guarantee termination on Datalog/left-recursive subsets and compute well-founded negation.
3. **Exact Rational & Finite-Domain Constraints (`CLP(Q)` / `CLP(FD)` / `CLP(Z)`):** Solves linear equations over exact arbitrary-precision fractions (`1/3 + 1/6 = 1/2` with zero IEEE-754 float drift) inside logical deduction.

---

## 2. Deep-Research Directory of `5` Modern Prolog Engines

| Engine & Repository | Background & Core Architecture | Key People Involved | Country & Founding Institutions | Last Activity & License |
| :--- | :--- | :--- | :--- | :--- |
| **[SWI-Prolog](https://github.com/SWI-Prolog/swipl-devel)** | Started in 1987 at Univ. of Amsterdam; flagship C Prolog VM featuring SLG incremental tabling, well-founded semantics, CLP(FD)/CLP(Q), and zero-copy Python Janus & Java JPL bridges. | Jan Wielemaker, Bart Demoen, Markus Triska | [🇳🇱 Netherlands](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/nl-netherlands.md)<br>University of Amsterdam, VU Amsterdam & CWI | `Active (2026-12)`<br>`BSD-2-Clause` |
| **[Scryer Prolog](https://github.com/mthom/scryer-prolog)** | Modern ISO-conforming Warren Abstract Machine (WAM) written in safe Rust with compact character-list strings, CLP(B)/CLP(Z), and WebAssembly support. | Mark Thom, Markus Triska, Ulrich Neumerkel | [🇨🇦 Canada](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/ca-canada.md) · [🇦🇹 Austria](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/at-austria.md)<br>University of Lethbridge & TU Wien collaborators | `Active (2026-11)`<br>`BSD-3-Clause` |
| **[Trealla Prolog](https://github.com/trealla-prolog/trealla-prolog)** | Compact, dependency-light ISO Prolog interpreter in plain C with first-class WASI/WebAssembly sandboxing and sub-megabyte binary size. | Andrew Davidson (@infradig) | [🇦🇺 Australia](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/au-australia.md)<br>Independent Open Source | `Active (2026-12)`<br>`MIT` |
| **[Ciao Prolog](https://github.com/ciao-lang/ciao)** | Multi-paradigm Prolog system pioneering abstract-interpretation static verification (CiaoPP), optional static assertions/types, and goal-directed s(CASP). | Manuel Hermenegildo, Francisco Bueno, José F. Morales, Pedro López-García | [🇪🇸 Spain](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/es-spain.md)<br>IMDEA Software Institute & Universidad Politécnica de Madrid (UPM) | `Active (2026-12)`<br>`LGPL-2.1` |
| **[GNU Prolog](https://github.com/didoudiaz/gprolog)** | Native-code ISO Prolog compiler with a fast integrated Finite-Domain constraint solver (FD) compiling Prolog directly into standalone machine executables. | Daniel Diaz, Philippe Codognet | [🇫🇷 France](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/fr-france.md)<br>University of Paris 1 Panthéon-Sorbonne & Inria Rocquencourt | `Active (2026-10)`<br>`GPL-3.0 / LGPL-3.0` |

---

## 3. Reference ISO Prolog with `SLG` Tabling & Exact Rational Constraints (`SWI-Prolog`)

```prolog
:- use_module(library(clpq)).
:- table reachable_facility/2.

reachable_facility(A, B) :- transport_link(A, B).
reachable_facility(A, C) :- reachable_facility(A, B), transport_link(B, C). % Terminates via SLG tabling!

valid_dosing_split(MorningMg, EveningMg, MaxDailyMg) :-
    { MorningMg >= 0, EveningMg >= 0,
       MorningMg + EveningMg =< MaxDailyMg,
       MorningMg =:= 2 * EveningMg }.
```

## Primary References
- J. A. Robinson, *"A Machine-Oriented Logic Based on the Resolution Principle"*, *JACM* 12(1), 1965.
- Jan Wielemaker et al., *"SWI-Prolog"*, *Theory and Practice of Logic Programming (TPLP)* 12(1–2), 2012: https://www.swi-prolog.org/
