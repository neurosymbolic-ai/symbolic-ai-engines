# Datalog & Deductive Databases: `Soufflé`, `CozoDB`, `RDFox`, and Semi-Naive `PTIME` Closure

[← `Symbolic AI Engines` Master README](../README.md) · [📊 Engine Comparison CSV](../data/symbolic-ai-engines-matrix.csv) · [🔎 Stage 1: `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)

**Datalog** is the foundational workhorse of scalable deductive reasoning, program analysis, security reachability, and enterprise ontology materialization. By restricting Prolog's Horn clauses to **function-free (`Datalog`) or stratified-negation/aggregation rules**, Datalog eliminates non-termination and guarantees **polynomial-time (`PTIME`) data complexity** with respect to the number of ground facts—regardless of rule evaluation order.

---

## 1. Why Engineers Choose Datalog Over General Prolog or Imperative Loops

1. **Guaranteed Termination & Confluence:** Every pure/stratified Datalog program converges to a **unique minimal Herbrand model (least fixed point)** in polynomial time $O(|\mathcal{D}|^k)$. Unlike Turing-complete Prolog, rule reordering or left-recursive `ancestor(X, Z) :- ancestor(X, Y), parent(Y, Z)` clauses never loop infinitely.
2. **Semi-Naive Bottom-Up Evaluation:** Instead of recomputing joins across already-known facts on iteration $i$, semi-naive evaluation restricts relational joins strictly to newly derived delta tuples $\Delta R^{(i-1)}$, turning transitive graph and bill-of-materials closures into cache-friendly hash/B-tree joins.
3. **Stratified Negation & Lattice Aggregations:** Modern engines partition rules into dependency strata so `not sanctioned(Vendor)` or `min/sum/count` aggregations evaluate deterministically once lower strata saturate.

---

## 2. Leading Open-Source & Industrial Datalog Engines

| Engine | Implementation & Execution Model | Key Strengths | License / Repo |
| :--- | :--- | :--- | :--- |
| **[Soufflé](https://github.com/souffle-lang/souffle)** | Compiles declarative Datalog specifications into specialized, multi-threaded **native C++** (`Brie` / `B-tree` indexes) | Billion-tuple static program analysis (`DOOP`), network/IAM policy verification, algebraic datatypes (`ADTs`) | UPL-1.0 (`souffle-lang/souffle`) |
| **[CozoDB](https://github.com/cozodb/cozo)** | Transactional **Rust** relational-graph-vector database queried via Datalog + built-in graph algorithms & time-travel | Embeddable in Python/JS/Rust/JVM (`RocksDB`/`SQLite`/in-memory); ideal hybrid transactional memory for AI agents | MPL-2.0 (`cozodb/cozo`) |
| **[Crepe / Ascent (Rust)](https://github.com/s-arash/ascent)** | Rust procedural macros compiling Datalog + lattice rules (`Ascent` supports Byods/e-graphs) directly into zero-overhead Rust structs | Sub-millisecond in-process embedded reasoning inside Rust services | MIT |
| **[AbcDatalog (Java)](https://github.com/HarvardPL/AbcDatalog)** | Clean pure-Java reference engines (semi-naive, `Datalog+/-`, provenance) developed at Harvard PL | Lightweight JVM embeddability for teaching and business-rule prototyping | BSD-3 (`HarvardPL/AbcDatalog`) |
| **[RDFox](https://www.oxfordsemantic.tech/) & Datomic** | In-memory parallel incremental Datalog + `OWL 2 RL` (`RDFox`) & immutable temporal EAVt Datalog (`Datomic`) | Incremental retraction/maintenance (`DRed` / `Backward-Forward`) in sub-millisecond enterprise SLAs | Commercial |

---

## 3. Reference Datalog Specification (`Soufflé` Supply-Chain & Sanction Audit)

```prolog
.decl supplier_tier(company: symbol, upstream: symbol)
.decl sanctioned(entity: symbol)
.decl tainted_vendor(company: symbol)

// Recursive transitive closure (terminates in PTIME even on cyclic ownership graphs!)
tainted_vendor(X) :- sanctioned(X).
tainted_vendor(X) :- supplier_tier(X, Y), tainted_vendor(Y).

.decl cleared_partner(company: symbol)
// Stratified negation: evaluated only after tainted_vendor reaches fixed point
cleared_partner(X) :- supplier_tier(X, _), !tainted_vendor(X).
```

*Run the self-contained naive vs. semi-naive Datalog benchmark (`27.8×` fewer join operations) in [`../examples/symbolic_engines_stdlib_suite.py`](../examples/symbolic_engines_stdlib_suite.py).*

## Primary References
- Serge Abiteboul, Richard Hull, Victor Vianu, *Foundations of Databases*, Addison-Wesley, 1995: http://webdam.inria.fr/Alice/
- Herbert Jordan, Bernhard Scholz, Pavle Subotić, *"Soufflé: On Synthesis of Program Analyzers"*, CAV 2016: https://github.com/souffle-lang/souffle
