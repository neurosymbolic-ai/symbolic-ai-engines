# Answer Set Programming (`ASP` — `5` Engines): `Potassco Clingo`, `DLV2/WASP`, `Alpha`, `s(CASP)` & `ILASP`

[← `Symbolic AI Engines` Master README](../README.md) · [📊 `57`-Engine CSV](../data/symbolic-ai-engines-catalog.csv) · [🏭 `Who Uses Symbolic Engines?`](../adopters-and-projects/who-uses-symbolic-ai-engines.md) · [🌍 `Global AI Nations`](https://github.com/world-ai-observatory/global-ai-nations-scorecard)

Grounded in the **Stable-Model Semantics** of **Michael Gelfond** and **Vladimir Lifschitz** (1988) and coined as a paradigm by Lifschitz, Ilkka Niemelä ([🇫🇮 Finland](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/fi-finland.md)), and Victor Marek (1999), **Answer Set Programming (`ASP`)** is the premier declarative formalism for **NP-complete and $\Sigma_2^P$-complete combinatorial scheduling, configuration, diagnosis, and non-monotonic common-sense defaults with exceptions**.

![Pure symbolic solvers: Drools Phreak, Z3 DPLL(T), and Clingo CDNL](../images/drools-z3-clingo-solvers.png)

---

## 1. Architectural Variants Across Modern ASP Engines

1. **Ground-and-Solve (`Potassco Clingo` & `DLV2/WASP`):** Semi-naive grounder (`Gringo` / `I-DLV`) instantiates finite-domain variables before a Conflict-Driven Nogood Learning (`CDNL`) solver (`Clasp` / `WASP`) finds stable models with unfounded-set loop elimination and `#minimize` multi-criteria optimization.
2. **Lazy-Grounding ASP (`Alpha` — TU Wien):** Interleaves grounding with `CDNL` search on demand to avoid memory blowup over large numeric domains.
3. **Top-Down Goal-Directed Constraint ASP (`s(CASP)` — IMDEA Spain & UT Dallas):** Executes ASP queries without grounding the whole program and outputs human-readable justification trees for regulated legal/medical explanations.
4. **Inductive ASP (`ILASP` — Imperial College London):** Learns non-monotonic ASP rules and preferences directly from positive/negative examples.

---

## 2. Deep-Research Directory of `5` ASP Engines

| Engine & Repository | Background & Core Architecture | Key People Involved | Country & Founding Institutions | Last Activity & License |
| :--- | :--- | :--- | :--- | :--- |
| **[Potassco Clingo](https://github.com/potassco/clingo)** | Unifies the Gringo semi-naive grounder and Clasp CDNL solver with multi-shot Python/C++ APIs and linear-difference/CSP theory plugins (clingo-dl, clingcon). | Torsten Schaub, Roland Kaminski, Martin Gebser, Benjamin Kaufmann | [🇩🇪 Germany](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/de-germany.md)<br>University of Potsdam & Potassco Solutions | `Active (2026-11)`<br>`MIT` |
| **[DLV2 & WASP](https://github.com/alviano/wasp)** | Disjunctive Answer Set Programming grounder/solver stack engineered for Sigma_2^P reasoning, database query answering, and unsatisfiable-core weak-constraint optimization. | Nicola Leone, Mario Alviano, Francesco Calimeri, Carmine Dodaro, Wolfgang Faber | [🇮🇹 Italy](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/it-italy.md) · [🇦🇹 Austria](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/at-austria.md)<br>University of Calabria & Alpen-Adria-Universität Klagenfurt | `Active (2026-02)`<br>`Apache-2.0` |
| **[Alpha ASP](https://github.com/alpha-asp/Alpha)** | JVM lazy-grounding ASP solver avoiding the grounding bottleneck over large numeric/object domains by interleaving CDNL search with on-demand rule instantiation. | Antonius Weinzierl, Thomas Eiter, Gerhard Friedrich, Richard Taupe | [🇦🇹 Austria](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/at-austria.md) · [🇫🇮 Finland](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/fi-finland.md)<br>TU Wien, AAU Klagenfurt, Siemens Austria & Aalto University | `Active (2026-10)`<br>`GPL-3.0` |
| **[s(CASP)](https://github.com/SWI-Prolog/sCASP)** | Query-driven top-down Constraint ASP engine executing non-monotonic stable-model rules without full grounding and emitting human-readable proof/justification trees. | Joaquín Arias, Gopal Gupta, Elmer Salazar, Jan Wielemaker | [🇪🇸 Spain](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/es-spain.md) · [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md) · [🇳🇱 Netherlands](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/nl-netherlands.md)<br>IMDEA Software / URJC Madrid, UT Dallas & CWI | `Active (2026)`<br>`BSD-3-Clause` |
| **[ILASP](https://www.ilasp.com/)** | Inductive Learning of Answer Set Programs system capable of inducing non-monotonic ASP choice rules, hard constraints, and weak preferences from noisy examples. | Mark Law, Alessandra Russo, Krysia Broda | [🇬🇧 United Kingdom](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/uk-united-kingdom.md)<br>Imperial College London | `Active v4 (2026)`<br>`Free Academic / Commercial` |

## Primary References
- Michael Gelfond, Vladimir Lifschitz, *"The Stable Model Semantics for Logic Programming"*, ICLP 1988.
- Martin Gebser, Roland Kaminski, Benjamin Kaufmann, Torsten Schaub, *"Multi-shot ASP solving with clingo"*, *TPLP* 19(1), 2019: https://arxiv.org/abs/1405.3694
- Joaquín Arias et al., *"Constraint Answer Set Programming without Grounding"* (`s(CASP)`), *TPLP* 18(3–4), 2018.
