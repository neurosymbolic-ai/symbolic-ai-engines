# E-Graphs & Equality Saturation (`2` Engines): `egg` and `egglog`

[← `Symbolic AI Engines` Master README](../README.md) · [📊 `57`-Engine CSV](../data/symbolic-ai-engines-catalog.csv) · [🏭 `Who Uses Symbolic Engines?`](../adopters-and-projects/who-uses-symbolic-ai-engines.md) · [🌍 `Global AI Nations`](https://github.com/world-ai-observatory/global-ai-nations-scorecard)

Classical term rewriting suffers from the **phase-ordering problem**: destructively applying rewrite $A \to B$ may permanently block a globally superior rewrite sequence $A \to C \to D$. **Equality Saturation** over **E-Graphs** (equivalence graphs, rooted in Greg Nelson & Derek Oppen's 1980 congruence closure and revolutionized for program optimization by Ross Tate et al. 2009 and **`egg` / `egglog`** at the University of Washington) applies all equational rewrites **non-destructively in parallel**, storing exponentially many equivalent programs in polynomial space.

---

## 1. Deep-Research Directory of E-Graph Engines

| Engine & Repository | Background & Core Architecture | Key People Involved | Country & Founding Institutions | Last Activity & License |
| :--- | :--- | :--- | :--- | :--- |
| **[egg](https://github.com/egraphs-good/egg)** | POPL 2021 Rust library introducing amortized e-class congruence-closure rebuilding, enabling fast non-destructive equality saturation for compilers and numerical expression synthesis. | Max Willsey, Chandrakana Nandi, Yisu Remy Wang, Zachary Tatlock | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>University of Washington & UC Berkeley | `Active (2026-09)`<br>`MIT` |
| **[egglog](https://github.com/egraphs-good/egglog)** | PLDI 2023 engine unifying semi-naive relational Datalog with e-graph equational rewriting and lattice analyses in one fixpoint language (Rust + Python bindings). | Yihong Zhang, Max Willsey, Remy Wang, Zachary Tatlock | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>University of Washington & UC Berkeley | `Active (2026-12)`<br>`MIT` |

---

## 2. Why `egglog` Bridges Compiler Rewriting and Symbolic AI

- **`egglog` (`PLDI 2023`)** unifies **Datalog** (`PTIME` relational fixpoints) with **congruence closure** (`(rewrite (Mul x 2) (Shl x 1))`) and lattice analyses—powering WebAssembly/Rust compiler optimization (`Cranelift` in `Wasmtime`), tensor computation-graph fusion, and symbolic algebra simplification.

## Primary References
- Max Willsey et al., *"egg: Fast and Extensible Equality Saturation"*, POPL 2021: https://arxiv.org/abs/2004.03082
- Yihong Zhang et al., *"Better Together: Unifying Datalog and Equality Saturation"* (`egglog`), PLDI 2023: https://arxiv.org/abs/2304.04332
