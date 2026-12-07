# Epistemic Logic (`Kleene K3`), Truth Maintenance (`JTMS`), and `AGM` Belief Revision

[← `Symbolic AI Engines` Master README](../README.md) · [📊 Engine Comparison CSV](../data/symbolic-ai-engines-matrix.csv) · [🔎 Stage 1: `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)

Classical monotonic logic assumes facts only accumulate ($\Gamma \subseteq \Gamma'$). Real-world operational systems face **incomplete knowledge (`UNKNOWN`)** and **mutating/retracted premises** (*"Vendor Helvetia was `APPROVED` at Turn 2, then `SANCTIONED` at Turn 12"*).

In append-only LLM context windows, retracted premises leave behind stale downstream conclusions (**"Zombie Context"**). Classical Symbolic AI solved both problems forty years ago through **Strong Kleene 3-Valued Logic (`K3`)**, **Justification Truth Maintenance Systems (`JTMS`, Doyle 1979)**, and **Alchourrón–Gärdenfors–Makinson (`AGM`, 1985) Belief Revision**.

![AGM Belief Revision Dependency DAG Cascade Contraction](../images/agm-agm-belief-revision-dependency-dag.png)

---

## 1. Strong Kleene 3-Valued Epistemic Gate (`K3`: `FALSE < UNKNOWN < TRUE`)

Ordering truth values on the epistemic lattice $\text{FALSE} (-1) < \text{UNKNOWN} (0) < \text{TRUE} (+1)$ with $a \land b = \min(a, b)$ and $a \lor b = \max(a, b)$ yields a sound **Abstention & State-Acquisition Gate**:
- $\text{FALSE} \land \text{UNKNOWN} = \mathbf{\text{FALSE}}$ $\rightarrow$ **Immediate `REJECT`** (one known violation suffices to block execution without waiting for missing sensors).
- $\text{TRUE} \land \text{UNKNOWN} = \mathbf{\text{UNKNOWN}}$ $\rightarrow$ **`ABSTAIN_FETCH_STATE`** (forbids guessing when a required precondition has not yet been queried).
- $\text{TRUE} \land \text{TRUE} = \mathbf{\text{TRUE}}$ $\rightarrow$ **`COMMIT`**.

---

## 2. `AGM` Belief Revision & `JTMS` Cascade Contraction

Under the **AGM Postulates** (*Success*, *Inclusion*, *Vacuity*, *Consistency*, *Extensionality*, and *Minimal Change / Preservation*, extended to multi-step updates by **Darwiche & Pearl 1997**):
1. Every derived belief $D_i$ stores its explicit **support set** of premises/lemmas in a directed Justification DAG.
2. **Contraction ($K \div p$) before Expansion ($+ \neg p$, Levi Identity):** When premise $F_1$ changes from `APPROVED` to `SANCTIONED`, breadth-first traversal over the Justification DAG deterministically retracts all downstream conclusions ($D_1, D_2$) supported solely by $F_1$, while strictly **preserving** unrelated beliefs ($F_2$).

*Execute both mechanisms in standard-library Python:*
- `python3 examples/agm_belief_revision_jtms.py`
- `python3 examples/symbolic_engines_stdlib_suite.py`

## Primary References
- Carlos E. Alchourrón, Peter Gärdenfors, David Makinson, *"On the Logic of Theory Change: Partial Meet Contraction and Revision Functions"*, *Journal of Symbolic Logic* 50(2), 510–530, 1985: https://doi.org/10.2307/2274239
- Jon Doyle, *"A Truth Maintenance System"*, *Artificial Intelligence* 12(3), 231–272, 1979.
- Adnan Darwiche, Judea Pearl, *"On the Logic of Iterated Belief Revision"*, *Artificial Intelligence* 89(1–2), 1–29, 1997.
