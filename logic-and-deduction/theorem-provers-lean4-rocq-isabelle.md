# Interactive Theorem Provers & Dependent Type Theory: `Lean 4`, `Rocq (Coq)`, and `Isabelle/HOL`

[← `Symbolic AI Engines` Master README](../README.md) · [📊 Engine Comparison CSV](../data/symbolic-ai-engines-matrix.csv) · [🔎 Stage 1: `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)

When even a `0.0001%` solver implementation bug is unacceptable—such as proving cryptographic primitives, seL4 operating-system microkernels, AWS `Cedar` authorization soundness, or Olympiad mathematics—**Interactive Theorem Provers (`ITPs`)** reduce all mathematical truth to checking a proof term inside a **tiny, auditable trusted kernel (`de Bruijn` criterion)**.

---

## 1. Comparison of Flagship Proof Assistants

| System | Logical Foundation | Kernel Trust Architecture | Automation Tactics | Ecosystem / Repo |
| :--- | :--- | :--- | :--- | :--- |
| **[Lean 4](https://github.com/leanprover/lean4)** | Calculus of Inductive Constructions (`CIC`, Dependent Types) | Small C++/Lean kernel + standalone external checkers (`lean4checker`, `nanoda`) | `simp`, `omega` (Presburger), `linarith`, `aesop`, `bv_decide` (verified SAT) | Apache 2.0 (`Mathlib4` `1.5M+` LoC, `Cedar` specs) |
| **[Rocq / Coq](https://github.com/rocq-prover/rocq)** | Predicative Calculus of Inductive Constructions (`pCIC`) | Small OCaml typechecker; verified extraction to OCaml/Haskell/Scheme (`CompCert` C compiler) | `lia`, `ring`, `auto`, `Hammer` (`CoqHammer`) | LGPL-2.1 |
| **[Isabelle/HOL](https://isabelle.in.tum.de/)** | Classical Higher-Order Logic (`HOL`) | **Milner `LCF` architecture**: abstract `thm` ML type constructible *only* via kernel inference primitives | **`Sledgehammer`** (calls external ATPs/SMTs `Vampire`, `E`, `Z3`, `cvc5` & reconstructs kernel proofs!) | BSD (`seL4` OS verification, `Archive of Formal Proofs`) |

---

## 2. Reference `Lean 4` Decidable Gate + Soundness Proof

```lean
def checkCreditCap (amountUsd maxCapUsd : Nat) (sanctioned : Bool) : Bool :=
  (!sanctioned) && (amountUsd <= maxCapUsd)

theorem credit_gate_sound (amt cap : Nat) (s : Bool) :
    checkCreditCap amt cap s = true → s = false ∧ amt ≤ cap := by
  simp [checkCreditCap]
```

## Primary References
- Leonardo de Moura, Sebastian Ullrich, *"The Lean 4 Theorem Prover and Programming Language"*, CADE-28, 2021: https://lean-lang.org/papers/lean4.pdf
- Jasmin Blanchette et al., *"Hammering towards QED"* (`Isabelle Sledgehammer`), *J. Formalized Reasoning*, 2016.
