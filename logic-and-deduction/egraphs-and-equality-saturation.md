# E-Graphs & Equality Saturation: `egg` and `egglog` (Unifying Datalog with Term Rewriting)

[← `Symbolic AI Engines` Master README](../README.md) · [📊 Engine Comparison CSV](../data/symbolic-ai-engines-matrix.csv) · [🔎 Stage 1: `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)

Classical term-rewriting engines suffer from the **phase-ordering problem**: applying rewrite rule $A \to B$ destructively mutates the AST, potentially blocking a better rewrite $A \to C$. **Equality Saturation** over **E-Graphs** (equivalence graphs, popularized in Rust by **`egg`** and unified with Datalog in **`egglog`**) applies all equational rewrite rules **non-destructively in parallel**, compactly representing exponentially many equivalent expressions in polynomial space via congruence closure before extracting the globally optimal term.

---

## 1. Architectural Breakthrough of `egg` & `egglog`

1. **E-Classes & E-Nodes + Rebuilt Congruence Closure:** An e-graph groups equivalent expressions into **e-classes** ($a \times 2 \equiv a \ll 1$); `egg` amortized congruence-closure rebuilding to run `10×–100×` faster than SMT-embedded e-graphs.
2. **`egglog` (PLDI 2023 — Datalog $\cup$ Equality Saturation):** Unifies relational **Datalog** (`PTIME` Horn rules, semi-naive evaluation) with **equational reasoning** (`(rewrite (Mul x 2) (Shl x 1))`) and lattice analyses inside one declarative fixpoint language—powering ` Cranelift` compiler backends, algebraic simplifiers (`SymPy`/tensor graph compilers), and hardware CAD synthesis.

---

## 2. Primary Repositories & Papers
- **[`egraphs-good/egg`](https://github.com/egraphs-good/egg)** — Max Willsey et al., *"egg: Fast and Extensible Equality Saturation"*, POPL 2021 (MIT, Rust): https://arxiv.org/abs/2004.03082
- **[`egraphs-good/egglog`](https://github.com/egraphs-good/egglog)** — Yihong Zhang et al., *"Better Together: Unifying Datalog and Equality Saturation"*, PLDI 2023 (MIT, Rust & `egglog` Python bindings): https://arxiv.org/abs/2304.04332
