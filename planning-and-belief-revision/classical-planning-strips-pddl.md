# Classical & Numeric Automated Planning: `STRIPS`, `PDDL`, and `Fast Downward`

[← `Symbolic AI Engines` Master README](../README.md) · [📊 Engine Comparison CSV](../data/symbolic-ai-engines-matrix.csv) · [🔎 Stage 1: `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)

When an AI system must synthesize a **provably valid multi-step sequence of state-mutating actions** (warehouse robotics, cloud remediation runbooks, manufacturing assembly, logistics routing), **Automated Planning (`STRIPS` / `PDDL`)** searches an explicit symbolic state-transition model $(\mathcal{S}, s_0, \mathcal{G}, \mathcal{A})$ where every action $a \in \mathcal{A}$ declares formal **`preconditions`**, **`add` effects**, and **`delete` effects**.

---

## 1. Core Planning Formalisms & Search Algorithms

1. **`PDDL` (`Planning Domain Definition Language` 1.2 → 2.1 → 3.1):** cleanly separates the reusable `:domain` (types, predicates, numeric fluents, action schemas) from a specific `:problem` instance (`:objects`, `:init` ground state, `:goal` formula, `:metric`).
2. **Domain-Independent Delete-Relaxation & Landmark Heuristics:** Planners compute admissible or informative heuristics automatically from the `PDDL` structure—such as Hoffmann's **`FF` ($h^{\text{FF}}$)**, **Landmark-Cut ($h^{\text{LM-cut}}$)** for optimal $A^*$ search, and red-black state abstractions (**`Fast Downward`**)—without domain-specific hand-crafted reward shaping.
3. **Plan Validators (`VAL` / `INVAL`):** Independently verify any proposed action sequence (including LLM-proposed plans in `LLM-Modulo` loops) in linear time $O(|\pi|)$, pinpointing the exact step index and unsatisfied precondition on failure.

---

## 2. Leading Open-Source Planning Ecosystems
- **[Fast Downward](https://github.com/aibasel/downward)** (GPL-3.0, C++, University of Basel — gold-standard classical optimal & satisficing planner).
- **[Unified Planning (`AIPlan4EU`)](https://github.com/aiplan4eu/unified-planning)** (Apache 2.0, Python meta-library unifying classical, numeric `ENHSP`, temporal, and hierarchical `HTN` planners behind one typed Python API).
- **[VAL (`KCL-Planning/VAL`)](https://github.com/KCL-Planning/VAL)** (Official International Planning Competition `PDDL` plan & continuous-effect validator).

## Primary References
- Malik Ghallab, Dana Nau, Paolo Traverso, *Automated Planning and Acting*, Cambridge University Press, 2016.
- Malte Helmert, *"The Fast Downward Planning System"*, *JAIR* 26, 191–246, 2006: https://github.com/aibasel/downward
