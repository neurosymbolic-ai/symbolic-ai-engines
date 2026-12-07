# SAT & SMT Solvers: `Z3`, `cvc5`, `CaDiCaL`, `DPLL(T)`, and Minimal `UNSAT` Cores

[← `Symbolic AI Engines` Master README](../README.md) · [📊 Engine Comparison CSV](../data/symbolic-ai-engines-matrix.csv) · [🔎 Stage 1: `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)

**Satisfiability Modulo Theories (`SMT`)** solvers generalize Boolean `CDCL` SAT solvers (`CaDiCaL`, `Kissat`) with exact, decidable background theories ($T$)—linear and nonlinear real/integer arithmetic (`QF_LRA`, `QF_LIA`, `NRA`), fixed-width IEEE-754 floats & bit-vectors (`QF_BV`, `QF_FP`), arrays (`QF_AX`), strings/regexes (`QF_SLIA`), and algebraic datatypes.

They power formal hardware verification, AWS IAM policy verification (`Zelkova` / `Cedar`), compiler equivalence checking (`Alive2`), and **counterexample-guided `LLM-Modulo` critics**.

---

## 1. How `DPLL(T)` Produces Mathematical Counterexamples & `UNSAT` Cores

1. **Boolean Abstraction + Theory Solvers:** A `CDCL` SAT core assigns truth values to Boolean atoms representing theory predicates ($x + 2y \le 2000$), while theory solvers (dual Simplex for linear arithmetic, congruence closure for equality `EUF`, bit-blasting for `BV`) check joint feasibility and return **theory conflict clauses** whenever a partial assignment is mathematically impossible.
2. **Exact Witness Models (`SAT`) vs. Minimal `UNSAT` Cores (`UNSAT`):**
   - If satisfiable (`sat`), `get-model` returns a concrete mathematical assignment proving feasibility.
   - If unsatisfiable (`unsat`), `get-unsat-core` extracts the **minimal conflicting subset of named assertions** (e.g., `(proposed_dose_850mg_bid lab_egfr_24 policy_metformin_egfr_min_30)`), giving downstream systems or humans an exact formal explanation of *why* an action was blocked.

---

## 2. Leading Open-Source SAT & SMT Solvers

| Solver | Specialty | License / Repo |
| :--- | :--- | :--- |
| **[Microsoft Z3](https://github.com/Z3Prover/z3)** | Universal industrial SMT prover (`z3-solver` Python, C++, Java, Rust bindings), optimization (`Optimize`), horn-clause `Spacer` CHC engine | MIT (`Z3Prover/z3`) |
| **[cvc5](https://github.com/cvc5/cvc5)** | Stanford / Iowa SOTA on strings/regexes (`QF_SLIA`), finite sets, relations, sygus syntax-guided synthesis, and fine-grained `Alethe` proofs | BSD-3 (`cvc5/cvc5`) |
| **[CaDiCaL](https://github.com/arminbiere/cadical) & [Kissat](https://github.com/arminbiere/kissat)** | Pure propositional `CDCL` SAT competition winners (`DIMACS CNF` + `DRAT`/`LRAT` machine-checkable unsatisfiability certificates) | MIT |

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
