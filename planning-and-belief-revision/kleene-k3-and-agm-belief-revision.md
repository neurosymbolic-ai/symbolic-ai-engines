# Epistemic Logic (`Kleene K3`), Temporal Graph Logic (`PyReason`), `JTMS` & `AGM` Belief Revision

[← `Symbolic AI Engines` Master README](../README.md) · [📊 `57`-Engine CSV](../data/symbolic-ai-engines-catalog.csv) · [🏭 `Who Uses Symbolic Engines?`](../adopters-and-projects/who-uses-symbolic-ai-engines.md) · [🌍 `Global AI Nations`](https://github.com/world-ai-observatory/global-ai-nations-scorecard)

Real-world agents operate under **partial observability (`UNKNOWN`)** and **retracted facts over time** (*"Supplier was cleared at Turn 2, then sanctioned at Turn 10"*). Append-only LLM prompts suffer from **belief inertia ("Zombie Context")** on [`AGM-Bench`](https://openreview.net/forum?id=2s1BujG84C). Symbolic AI solves this via **Strong Kleene `K3`**, **Generalized Annotated Temporal Logic (`PyReason`)**, **Doyle's `JTMS` (1979)**, and **Alchourrón–Gärdenfors–Makinson (`AGM`, 1985) Belief Contraction**.

![AGM Belief Revision Dependency DAG Cascade Contraction](../images/agm-agm-belief-revision-dependency-dag.png)

---

## 1. Deep-Research Directory of Temporal & Belief-Revision Engines

| Engine & Repository | Background & Core Architecture | Key People Involved | Country & Founding Institutions | Last Activity & License |
| :--- | :--- | :--- | :--- | :--- |
| **[PyReason](https://github.com/lab-v2/pyreason)** | Numba-JIT-accelerated Generalized Annotated Logic engine propagating open-world [l, u] truth intervals over temporal NetworkX property graphs with full rule-trace explainability. | Paulo Shakarian, Dyuman Aditya, Kaustuv Mukherji | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>Arizona State University (Lab-V2) | `Active (2026-10)`<br>`BSD-2-Clause` |
| **[Doyle JTMS & AGM Contraction DAGs](https://github.com/neurosymbolic-ai/symbolic-ai-engines/blob/main/examples/agm_belief_revision_jtms.py)** | Foundational 1979/1985 truth-maintenance and rational belief-contraction formalism tracking explicit premise-support DAGs to purge retracted 'zombie' agent conclusions. | Jon Doyle (JTMS); Carlos Alchourrón, Peter Gärdenfors, David Makinson (AGM) | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md) · [🇦🇷 Argentina](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/ar-argentina.md) · [🇸🇪 Sweden](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/se-sweden.md) · [🇦🇺 Australia](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/au-australia.md)<br>MIT AI Lab, Univ. of Buenos Aires, Lund University & Macquarie Univ. | `Active Reference (2026)`<br>`MIT (Reference Code)` |

---

## 2. Strong Kleene `K3` + `AGM` Contraction Mechanics

- **Epistemic Lattice ($\text{FALSE} < \text{UNKNOWN} < \text{TRUE}$):** $\text{TRUE} \land \text{UNKNOWN} = \text{UNKNOWN} \implies \text{ABSTAIN\_FETCH\_STATE}$; $\text{FALSE} \land \text{UNKNOWN} = \text{FALSE} \implies \text{REJECT}$ immediately.
- **Justification-DAG Contraction ($K \div p$):** Breadth-first traversal over explicit premise supports purges derived conclusions whose sole support was retracted while strictly preserving independent beliefs (*Inclusion* & *Preservation*).
- **Visual Reference Diagrams:** [Architecture](../images/agm-architecture-diagram.png) · [Flowchart](../images/agm-flowchart-diagram.png) · [Infographic](../images/agm-infographic.png) · [Schematic](../images/agm-schematic-diagram.png) · [Zombie-Context Attention Drift](../images/agm-zombie-context-attention-heatmap.png).
- **Runnable Stdlib Python Demos:** [`../examples/agm_belief_revision_jtms.py`](../examples/agm_belief_revision_jtms.py) & [`../examples/symbolic_engines_stdlib_suite.py`](../examples/symbolic_engines_stdlib_suite.py).
