# Symbolic AI Engines & Formal Logics — Engineering Guide, Complexity Matrix & Python Suite [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Modern machine-learning engineers routinely rediscover hard limits of probabilistic models—hallucinated arithmetic, violated constraints, non-terminating agent loops, and stale retracted facts—without a clear map of **which Symbolic AI formalism solves which exact problem**.

This repository is a practical, computer-science-grounded engineering reference across **all `10` core Symbolic AI families**: **Datalog**, **Prolog**, **Answer Set Programming (`ASP`)**, **SAT & SMT Solvers (`Z3`/`cvc5`)**, **Production Rules (`Drools` `Phreak`)**, **E-Graphs (`egglog`)**, **Interactive Theorem Provers (`Lean 4`)**, **Description Logics (`OWL 2` & `SHACL`)**, **Automated Planning (`PDDL`)**, and **Epistemic Logic (`Kleene K3`) + `AGM` Belief Revision**.

> **🧭 Quick Navigation:**
> - **🌐 Interactive Filterable Matrix (GitHub Pages):** [neurosymbolic-ai.github.io/symbolic-ai-engines](https://neurosymbolic-ai.github.io/symbolic-ai-engines/)
> - **📊 Machine-Readable Comparison CSV:** [`data/symbolic-ai-engines-matrix.csv`](data/symbolic-ai-engines-matrix.csv)
> - **🐍 Zero-Dependency Executable Python Suite:**
>   - [`examples/symbolic_engines_stdlib_suite.py`](examples/symbolic_engines_stdlib_suite.py) *(Semi-Naive `Datalog`, Robinson `Unification`, `UNSAT`-Core Gate, & `Kleene K3`)*
>   - [`examples/agm_belief_revision_jtms.py`](examples/agm_belief_revision_jtms.py) *(`AGM` Contraction + Revision via Justification Dependency DAG)*
> - **🧭 Companion Industry Vocabularies & `SHACL` Shapes:** **[`neurosymbolic-ai/ontologies-and-schemas`](https://github.com/neurosymbolic-ai/ontologies-and-schemas)** *(`Schema.org` `JSON-LD`, `SNOMED CT`, `WHO ATC`, `FIBO`, `W3C DPV`, `ISA-95`, `Brick`, `BFO` & `LinkML`)*.
> - **🔎 Prerequisite Stage-1 Repository:** **[`neurosymbolic-ai/symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)** *(how to extract clean discrete symbols & `JSON-LD` from raw prose, PDFs, and tables using `GLiNER`, `ypipe/gliner-neuro-symbolic-extractor`, `Docling`, and grammar decoders before invoking a symbolic engine)*.

---

## 1. Quick Engineering Decision Matrix: Which Symbolic Engine Should You Pick?

| If Your Engineering Problem Is... | Pick This Symbolic Formalism | Flagship Engines | Complexity & Termination | Dossier |
| :--- | :--- | :--- | :--- | :--- |
| **Recursive graph / ownership / IAM reachability over $10^4\text{–}10^9$ facts that MUST always terminate fast** | **1. Datalog** | `Soufflé`, `CozoDB`, `RDFox`, `Ascent` | **`PTIME` data complexity** · Guaranteed termination | [`datalog-and-deductive-databases.md`](logic-and-deduction/datalog-and-deductive-databases.md) |
| **Bidirectional AST / compound-term pattern matching, `DCG` parsing, or exact rational `CLP(Q)` rules** | **2. Prolog (`+ SLG` Tabling)** | `SWI-Prolog`, `Scryer Prolog`, `Trealla` | Turing-complete (`SLG` tabling tames left-recursion) | [`prolog-and-horn-unification.md`](logic-and-deduction/prolog-and-horn-unification.md) |
| **NP-hard shift scheduling, rostering, configuration, or default rules with exceptions** | **3. Answer Set Programming (`ASP`)** | `Potassco Clingo`, `DLV2`, `WASP` | `NP` / $\Sigma_2^P$ · Finite-domain termination | [`answer-set-programming-clingo.md`](logic-and-deduction/answer-set-programming-clingo.md) |
| **Linear/nonlinear math bounds, bitvectors, policy equivalence, or minimal `UNSAT` counterexamples** | **4. SAT & SMT Solvers** | `Microsoft Z3`, `cvc5`, `CaDiCaL` | `NP`-complete (`QF_LIA`/`QF_BV`) · Decidable QF theories | [`sat-and-smt-solvers-z3-cvc5.md`](logic-and-deduction/sat-and-smt-solvers-z3-cvc5.md) |
| **Microsecond stateful business/clinical compliance rules (`WHEN/THEN`) & `DMN` tables in JVM/C** | **5. Production Rules (`Rete`/`Phreak`)** | `Apache KIE Drools 10`, `CLIPS` | $\mu\text{s}$ incremental working-memory propagation | [`production-rules-rete-phreak-drools.md`](logic-and-deduction/production-rules-rete-phreak-drools.md) |
| **Compiler, SQL, or algebraic expression optimization where destructive rewrite order gets stuck** | **6. E-Graphs & Equality Saturation** | `egg`, `egglog` | Non-destructive congruence closure + Datalog | [`egraphs-and-equality-saturation.md`](logic-and-deduction/egraphs-and-equality-saturation.md) |
| **100% mathematical proof of an algorithm, protocol, or invariant checked by a tiny trusted kernel** | **7. Interactive Theorem Provers** | `Lean 4`, `Rocq (Coq)`, `Isabelle/HOL` | Fast deterministic kernel type/proof checking | [`theorem-provers-lean4-rocq-isabelle.md`](logic-and-deduction/theorem-provers-lean4-rocq-isabelle.md) |
| **Hierarchical biomedical/enterprise taxonomies (`OWA`) + strict graph schema validation (`CWA`)** | **8. `OWL 2` Description Logics + `SHACL`** | `ELK`, `HermiT`, `pySHACL`, `AllegroGraph`, `Stardog`, `Graphwise` | `PTIME` (`OWL 2 EL/RL` & core `SHACL`) | [`owl-description-logics-and-shacl.md`](ontologies-and-constraints/owl-description-logics-and-shacl.md) |
| **Synthesizing or validating multi-step action sequences with preconditions & side effects** | **9. Automated Planning (`PDDL`)** | `Fast Downward`, `Unified Planning`, `VAL` | `PSPACE` search · $O(|\pi|)$ linear plan validation | [`classical-planning-strips-pddl.md`](planning-and-belief-revision/classical-planning-strips-pddl.md) |
| **Abstaining on `UNKNOWN` state & cascade-retracting stale conclusions when facts change** | **10. `Kleene K3`, `JTMS` & `AGM` Revision** | `JTMS`, `ATMS`, `AGM` Dependency DAGs | $O(1)$ lattice · $O(|V|+|E|)$ BFS contraction | [`kleene-k3-and-agm-belief-revision.md`](planning-and-belief-revision/kleene-k3-and-agm-belief-revision.md) |

---

## 2. Quickstart: Run the Zero-Dependency Python Symbolic Suite

```bash
python3 examples/symbolic_engines_stdlib_suite.py
python3 examples/agm_belief_revision_jtms.py
```

---

## 3. Complete Index of Repository Subdirectories & Files

### `logic-and-deduction/` — Deductive, Constraint, Rewriting & Proof Engines
- **[`logic-and-deduction/datalog-and-deductive-databases.md`](logic-and-deduction/datalog-and-deductive-databases.md)** — Semi-naive evaluation, stratified negation, `PTIME` guarantees, `Soufflé`, `CozoDB`, `Ascent`, `AbcDatalog` & `RDFox`.
- **[`logic-and-deduction/prolog-and-horn-unification.md`](logic-and-deduction/prolog-and-horn-unification.md)** — Robinson unification, occurs-check, `SLD` vs. `SLG` tabling, `CLP(Q)` exact rationals, `SWI-Prolog`, `Scryer` & `Trealla`.
- **[`logic-and-deduction/answer-set-programming-clingo.md`](logic-and-deduction/answer-set-programming-clingo.md)** — Stable-model semantics, `Gringo` + `Clasp` `CDNL`, choice rules, and `#minimize` optimization ([diagram](images/drools-z3-clingo-solvers.png)).
- **[`logic-and-deduction/sat-and-smt-solvers-z3-cvc5.md`](logic-and-deduction/sat-and-smt-solvers-z3-cvc5.md)** — `CDCL` + `DPLL(T)` decision procedures (`Z3`, `cvc5`, `CaDiCaL`) and minimal `UNSAT`-core extraction.
- **[`logic-and-deduction/production-rules-rete-phreak-drools.md`](logic-and-deduction/production-rules-rete-phreak-drools.md)** — `Rete` alpha/beta networks vs. `Apache KIE Drools 10` lazy `Phreak` bitmasks and `DMN 1.5`.
- **[`logic-and-deduction/egraphs-and-equality-saturation.md`](logic-and-deduction/egraphs-and-equality-saturation.md)** — Non-destructive equality saturation (`egg`) and unified Datalog + equational rewriting (`egglog`).
- **[`logic-and-deduction/theorem-provers-lean4-rocq-isabelle.md`](logic-and-deduction/theorem-provers-lean4-rocq-isabelle.md)** — Dependent type theory (`Lean 4`, `Rocq`) and `LCF` higher-order logic (`Isabelle/HOL` + `Sledgehammer`).

### `ontologies-and-constraints/` — Semantic Taxonomies & Closed-World Shapes
- **[`ontologies-and-constraints/owl-description-logics-and-shacl.md`](ontologies-and-constraints/owl-description-logics-and-shacl.md)** — Open-World `OWL 2` profiles (`EL`, `RL`, `DL`) vs. Closed-World `W3C SHACL` shape validation across triple stores.

### `planning-and-belief-revision/` — State-Space Acting & Non-Monotonic Memory
- **[`planning-and-belief-revision/classical-planning-strips-pddl.md`](planning-and-belief-revision/classical-planning-strips-pddl.md)** — `STRIPS` / `PDDL` action models, delete-relaxation heuristics (`Fast Downward`), and linear-time `VAL` plan verification.
- **[`planning-and-belief-revision/kleene-k3-and-agm-belief-revision.md`](planning-and-belief-revision/kleene-k3-and-agm-belief-revision.md)** — Strong Kleene `K3` epistemic gates, Doyle `JTMS`, and `AGM` / `Darwiche–Pearl` cascade belief contraction ([DAG diagram](images/agm-agm-belief-revision-dependency-dag.png) · [architecture](images/agm-architecture-diagram.png) · [flowchart](images/agm-flowchart-diagram.png) · [infographic](images/agm-infographic.png) · [schematic](images/agm-schematic-diagram.png) · [attention drift](images/agm-zombie-context-attention-heatmap.png)).

### `examples/` & `data/` — Runnable Stdlib Code & Dataset
- **[`examples/symbolic_engines_stdlib_suite.py`](examples/symbolic_engines_stdlib_suite.py)** — Pure Python 3.10+ implementations of semi-naive `Datalog`, Robinson unification, `UNSAT`-core invariants, and `Kleene K3`.
- **[`examples/agm_belief_revision_jtms.py`](examples/agm_belief_revision_jtms.py)** — Justification Truth Maintenance DAG enforcing `AGM` *Success*, *Consistency*, *Inclusion*, and *Preservation*.
- **[`data/symbolic-ai-engines-matrix.csv`](data/symbolic-ai-engines-matrix.csv)** — Master 10-pillar comparison CSV.
- **[`CONTRIBUTING.md`](CONTRIBUTING.md)** · **[`CITATION.cff`](CITATION.cff)** · **[`LICENSE`](LICENSE)** (`CC BY 4.0` docs/data · `MIT` code).

---

## Complete `neurosymbolic-ai` 6-Repository Stack
1. **[`symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)** — Neural-to-symbolic grounding, `GLiNER` `INT8`, `json-ld-markdown`, `Docling` & grammar decoders.
2. **[`ontologies-and-schemas`](https://github.com/neurosymbolic-ai/ontologies-and-schemas)** — `Schema.org` `JSON-LD`, `SNOMED CT`, `FIBO`, `W3C DPV`, `Brick`, `PROV-O` & `SHACL` shapes.
3. **[`symbolic-ai-engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)** — `Datalog`, `Prolog`, `ASP` (`Clingo`), `SMT` (`Z3`), `Drools`, `E-Graphs`, `PDDL`, `Lean 4` & `AGM`.
4. **[`frameworks-and-architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures)** — `Scallop`, `DeepProbLog`, `LTNtorch`, `Synalinks`, `AlphaGeometry2`, `LLM-Modulo` & `LangChain` contrast.
5. **[`reasoning-datasets-and-benchmarks`](https://github.com/neurosymbolic-ai/reasoning-datasets-and-benchmarks)** — `28` evaluation suites (`ARC-AGI`, `BFCL V4`, `FOLIO`, `AGM-Bench`, `GSM-Symbolic`, `PlanBench`).
6. **[`mcp-and-agent-security`](https://github.com/neurosymbolic-ai/mcp-and-agent-security)** — MCP poisoning scanners, microVM/Wasm sandboxes, safe `Text-to-SQL` & symbolic pre-execution airlocks.

---

## Selected Literature on Deductive Solvers, Belief Revision & Symbolic Engines

- **[De Moura, L. & Bjørner, N. (TACAS 2008) — Z3: An Efficient SMT Solver](https://github.com/Z3Prover/z3)** — Satisfiability Modulo Theories (`QF_LIA`, `QF_LRA`, bit-vectors) and minimal `UNSAT` core extraction.
- **[Gebser, M. et al. — Potassco Clingo & Answer Set Programming](https://potassco.org/)** — Non-monotonic stable-model semantics for combinatorial configuration, diagnosis, and default reasoning.
- **[Alchourrón, Gärdenfors & Makinson (JSL, 1985) — On the Logic of Theory Change (AGM Postulates)](https://plato.stanford.edu/entries/logic-belief-revision/)** — Formal contraction and revision axioms preventing contradictory zombie state in long-horizon agents.
- **[What Is Symbolic AI? Logic Programming, Constraint Solvers & Rule Engines](https://www.iunera.com/kraken/neuro-symbolic-ai/what-is-symbolic-ai/)** — Architectural guide to Datalog, Prolog, SMT, production rule systems, and verifiable proof traces.
- **[Henry Kautz's Six Neuro-Symbolic Architectures & Solver-in-the-Loop Coupling](https://www.iunera.com/kraken/neuro-symbolic-ai/six-types-of-neuro-symbolic-ai-kautz-taxonomy-and-alphageometry/)** — How modern systems pair neural heuristic search with exact deductive and algebraic engines.
- **[JVM & CPU Symbolic Manifold Runtime Reference (YPipe)](https://ypipe.com/)** — Deterministic symbolic loop enforcing FOL/Kleene invariants and tool-call pre/post-conditions on local models.
