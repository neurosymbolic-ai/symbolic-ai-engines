# SAT, SMT & Combinatorial Constraint Programming (`7` Solvers): `Z3`, `cvc5`, `Bitwuzla`, `CaDiCaL`, `OR-Tools CP-SAT`, `MiniZinc` & `Gecode`

[← `Symbolic AI Engines` Master README](../README.md) · [📊 `57`-Engine CSV](../data/symbolic-ai-engines-catalog.csv) · [🏭 `Who Uses Symbolic Engines?`](../adopters-and-projects/who-uses-symbolic-ai-engines.md) · [🌍 `Global AI Nations`](https://github.com/world-ai-observatory/global-ai-nations-scorecard)

**Satisfiability Modulo Theories (`SMT`)** and **Constraint Programming (`CP-SAT`)** solvers combine conflict-driven clause learning (`CDCL`) with exact decision procedures for linear/nonlinear integer and real arithmetic (`QF_LIA`, `QF_LRA`, `NRA`), bit-vectors & IEEE-754 floats (`QF_BV`, `QF_FP`), strings/regexes (`QF_SLIA`), and global scheduling constraints (`alldifferent`, `cumulative`).

---

## 1. Why SMT & CP-SAT Power Formal Agent Airlocks

- **Witness Models (`sat`) vs. Minimal `UNSAT` Cores (`unsat`):** When an LLM-proposed action violates an invariant, `get-unsat-core` isolates the exact conflicting policy assertions (e.g., `(proposed_dose_850mg patient_egfr_24 renal_contraindication_rule)`), driving zero-hallucination [`LLM-Modulo`](https://github.com/neurosymbolic-ai/frameworks-and-architectures/blob/main/formal-laws/llm-modulo-framework.md) critique loops.
- **Machine-Checkable Unsatisfiability Certificates:** `CaDiCaL`/`Kissat` emit `DRAT`/`LRAT` proofs and `cvc5` emits `Alethe`/`Lean 4` proofs so even the solver itself does not have to be trusted blindly.

---

## 2. Deep-Research Directory of `7` SAT, SMT & CP Engines

| Engine & Repository | Background & Core Architecture | Key People Involved | Country & Founding Institutions | Last Activity & License |
| :--- | :--- | :--- | :--- | :--- |
| **[Microsoft Z3](https://github.com/Z3Prover/z3)** | ACM SIGPLAN/Herbrand-awarded industrial SMT prover covering QF_LIA, QF_LRA, bit-vectors, strings, algebraic datatypes, MaxSMT optimization, and Spacer Constrained Horn Clauses. | Leonardo de Moura, Nikolaj Bjørner, Christoph Wintersteiger | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>Microsoft Research (Redmond & Cambridge) | `Active (2026-12)`<br>`MIT` |
| **[cvc5](https://github.com/cvc5/cvc5)** | Successor to CVC4 excelling at strings/regexes (QF_SLIA), finite sets/relations, Syntax-Guided Synthesis (SyGuS), and machine-checkable Alethe/Lean proof certificates. | Clark Barrett, Cesare Tinelli, Andrew Reynolds, Haniel Barbosa | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>Stanford University & University of Iowa | `Active (2026-12)`<br>`BSD-3-Clause` |
| **[Bitwuzla](https://github.com/bitwuzla/bitwuzla)** | Perennial SMT-COMP champion specialized in fixed-size bit-vectors (QF_BV), IEEE-754 floating-point arithmetic (QF_FP), arrays, and uninterpreted functions. | Aina Niemetz, Mathias Preiner | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md) · [🇦🇹 Austria](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/at-austria.md)<br>Stanford University (roots at JKU Linz) | `Active (2026-12)`<br>`MIT` |
| **[CaDiCaL & Kissat](https://github.com/arminbiere/cadical)** | Reference CDCL propositional SAT solvers winning multiple SAT Competitions and emitting machine-verifiable DRAT/LRAT unsatisfiability proofs. | Armin Biere, Mathias Fleury, Katalin Fazekas | [🇩🇪 Germany](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/de-germany.md) · [🇦🇹 Austria](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/at-austria.md)<br>University of Freiburg & JKU Linz | `Active (2026-11)`<br>`MIT` |
| **[Google OR-Tools (CP-SAT)](https://github.com/google/or-tools)** | Multi-gold MiniZinc Challenge winner combining lazy clause generation (CDCL SAT), linear programming relaxations, and vehicle-routing/scheduling propagators. | Laurent Perron, Vincent Furnon, Frédéric Didi | [🇫🇷 France](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/fr-france.md) · [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>Google Research (Paris Operations Research Team) | `Active (2026-12)`<br>`Apache-2.0` |
| **[MiniZinc](https://github.com/MiniZinc/libminizinc)** | Solver-independent high-level constraint modeling language compiling global constraints (alldifferent, cumulative) down to CP-SAT, Gecode, Chuffed, or MIP backends. | Peter J. Stuckey, Guido Tack, Kim Marriott | [🇦🇺 Australia](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/au-australia.md)<br>Monash University & University of Melbourne (NICTA/Data61) | `Active (2026-12)`<br>`MPL-2.0` |
| **[Gecode](https://github.com/Gecode/gecode)** |  Modular C++ constraint-programming kernel pioneering copying-plus-recomputation state cloning and domain-consistent global constraint propagators. | Christian Schulte, Guido Tack, Mikael Z. Lagerkvist | [🇸🇪 Sweden](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/se-sweden.md) · [🇩🇪 Germany](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/de-germany.md)<br>KTH Royal Institute of Technology (Stockholm) & Saarland University | `Active (2026-12)`<br>`MIT` |

---

## 3. Reference `SMT-LIB2` Precondition Gate with Named `UNSAT` Core

```smt2
(set-option :produce-unsat-cores true)
(set-logic QF_LIA)
(declare-const single_dose_mg Int)
(declare-const egfr_ml_min Int)

(assert (! (= single_dose_mg 850) :named proposed_dose))
(assert (! (= egfr_ml_min 24) :named patient_egfr))
(assert (! (=> (< egfr_ml_min 30) (= single_dose_mg 0)) :named renal_contraindication_rule))

(check-sat)       ; -> unsat
(get-unsat-core)  ; -> (proposed_dose patient_egfr renal_contraindication_rule)
```

## Primary References
- Leonardo de Moura, Nikolaj Bjørner, *"Z3: An Efficient SMT Solver"*, TACAS 2008: https://github.com/Z3Prover/z3
- Haniel Barbosa et al., *"cvc5: A Versatile and Industrial-Strength SMT Solver"*, TACAS 2022: https://github.com/cvc5/cvc5
- Aina Niemetz, Mathias Preiner, *"Bitwuzla"*, CAV 2023: https://github.com/bitwuzla/bitwuzla
