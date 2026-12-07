# Interactive Theorem Provers & Formal Model Checkers (`5` Systems): `Lean 4`, `Rocq`, `Isabelle/HOL`, `Agda` & `Apalache`

[← `Symbolic AI Engines` Master README](../README.md) · [📊 `57`-Engine CSV](../data/symbolic-ai-engines-catalog.csv) · [🏭 `Who Uses Symbolic Engines?`](../adopters-and-projects/who-uses-symbolic-ai-engines.md) · [🌍 `Global AI Nations`](https://github.com/world-ai-observatory/global-ai-nations-scorecard)

Interactive Theorem Provers (`ITPs`) satisfy **N. G. de Bruijn's criterion** (pioneered in `Automath`, 1967, Eindhoven, [🇳🇱 Netherlands](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/nl-netherlands.md)): every proof—no matter how complex the tactic search or neural RL proposer—is verified down to foundational axioms by a **tiny, auditable trusted kernel**, eliminating solver bugs and LLM chain-of-thought hallucinations (`0%` false-theorem acceptance).

---

## 1. Deep-Research Directory of `5` Flagship Proof Assistants & Symbolic Checkers

| Engine & Repository | Background & Core Architecture | Key People Involved | Country & Founding Institutions | Last Activity & License |
| :--- | :--- | :--- | :--- | :--- |
| **[Lean 4](https://github.com/leanprover/lean4)** | Self-hosted dependent-type theorem prover and functional compiler powering the 1.5M+-line Mathlib4 library, AWS Cedar proofs, DeepMind AlphaProof, and Harmonic Aristotle. | Leonardo de Moura, Sebastian Ullrich, Mario Carneiro, Scott Morrison | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md) · [🇩🇪 Germany](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/de-germany.md)<br>Lean FRO, Microsoft Research & KIT Karlsruhe | `Active (2026-12)`<br>`Apache-2.0` |
| **[Rocq Prover (formerly Coq)](https://github.com/rocq-prover/rocq)** | ACM Software System Award-winning Predicative Calculus of Inductive Constructions assistant behind the formally verified CompCert C compiler, Four-Color Theorem, and Fiat-Crypto. | Gérard Huet, Thierry Coquand, Christine Paulin-Mohring, Matthieu Sozeau, Xavier Leroy | [🇫🇷 France](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/fr-france.md)<br>Inria, CNRS & Université Paris-Saclay | `Active (2026-12)`<br>`LGPL-2.1` |
| **[Isabelle/HOL](https://isabelle.in.tum.de/)** | Milner LCF-style Higher-Order Logic proof assistant featuring Sledgehammer ATP/SMT proof reconstruction; used to formally verify the seL4 operating-system microkernel. | Lawrence C. Paulson, Tobias Nipkow, Makarius Wenzel, Jasmin Blanchette | [🇬🇧 United Kingdom](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/uk-united-kingdom.md) · [🇩🇪 Germany](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/de-germany.md)<br>University of Cambridge & Technical University of Munich (TUM) | `Active (Isabelle2025/2026)`<br>`BSD-3-Clause` |
| **[Agda](https://github.com/agda/agda)** | Dependently typed functional programming language and constructive Martin-Löf type-theory proof assistant supporting cubical homotopy type theory. | Ulf Norell, Andreas Abel, Catarina Coquand, Jesper Cockx | [🇸🇪 Sweden](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/se-sweden.md) · [🇳🇱 Netherlands](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/nl-netherlands.md)<br>Chalmers University of Technology, Univ. of Gothenburg & TU Delft | `Active (2026-12)`<br>`MIT-style` |
| **[Apalache (TLA+ Symbolic Model Checker)](https://github.com/apalache-mc/apalache)** | Translates Leslie Lamport's TLA+ distributed-protocol specifications into Z3 SMT constraints for bounded inductive invariant checking without state-space explosion. | Igor Konnov, Jure Kukovec, Thanh-Hai Tran (TLA+ by Leslie Lamport) | [🇦🇹 Austria](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/at-austria.md) · [🇨🇭 Switzerland](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/ch-switzerland.md) · [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>TU Wien & Informal Systems (TLA+ at Microsoft Research) | `Active (2026-11)`<br>`Apache-2.0` |

---

## 2. Reference `Lean 4` Decidable Policy Gate + Machine-Checked Soundness Proof

```lean
def checkCreditCap (amountUsd maxCapUsd : Nat) (sanctioned : Bool) : Bool :=
  (!sanctioned) && (amountUsd <= maxCapUsd)

theorem credit_gate_sound (amt cap : Nat) (s : Bool) :
    checkCreditCap amt cap s = true → s = false ∧ amt ≤ cap := by
  simp [checkCreditCap]
```

## Primary References
- Leonardo de Moura, Sebastian Ullrich, *"The Lean 4 Theorem Prover and Programming Language"*, CADE-28, 2021: https://lean-lang.org/papers/lean4.pdf
- Gerwin Klein et al., *"seL4: Formal Verification of an OS Kernel"* (`Isabelle/HOL`), SOSP 2009.
- Xavier Leroy, *"Formal Verification of a Realistic Compiler"* (`CompCert` in `Coq`/`Rocq`), *CACM* 52(7), 2009.
