# Datalog & Deductive Databases (`13` Engines): `Soufflé`, `Nemo`, `Flix`, `Mangle`, `CozoDB`, `Ascent`, `Datafrog` & `RDFox`

[← `Symbolic AI Engines` Master README](../README.md) · [📊 `57`-Engine CSV](../data/symbolic-ai-engines-catalog.csv) · [🏭 `Who Uses Symbolic Engines?`](../adopters-and-projects/who-uses-symbolic-ai-engines.md) · [🌍 `Global AI Nations`](https://github.com/world-ai-observatory/global-ai-nations-scorecard)

**Datalog**—originating in late-1970s/1980s deductive database theory (Hervé Gallaire, Jack Minker, Jeffrey Ullman, Serge Abiteboul, David Maier)—is the foundational workhorse of scalable recursive graph reasoning, compiler alias analysis, supply-chain/IAM security auditing, and `OWL 2 RL` knowledge-graph materialization. By restricting Horn clauses to **function-free (`Datalog`) or stratified-negation/lattice rules**, Datalog guarantees **polynomial-time (`PTIME`) data complexity** and **guaranteed termination** regardless of clause order.

---

## 1. Algorithmic Core: Why Engineers Pick Datalog Over Imperative Graph Traversals

1. **Unique Minimal Herbrand Model & Confluence:** Every pure or stratified Datalog program converges to a single canonical least fixed point in $O(|\mathcal{D}|^k)$ time—even on cyclic ownership, bill-of-materials, or control-flow graphs where naive Prolog `SLD` recursion loops infinitely.
2. **Semi-Naive Delta Evaluation ($\Delta R^{(i-1)}$) & Worst-Case Optimal Joins (`Leapfrog Triejoin`):** Modern compilers (`Soufflé`, `Nemo`, `Datafrog`, `Ascent`) restrict iteration $i$ strictly to tuples newly derived at step $i-1$, backed by cache-friendly `Brie` tries, columnar scans, or incremental `Differential Dataflow` timestamps.
3. **Lattice Fixpoints & Stratified Aggregations:** Extensions such as `Flix`, `Ascent`, `Nemo`, and `Google Mangle` generalize Boolean truth values to complete lattices (shortest paths, intervals, security taint levels) while preserving deterministic convergence.

---

## 2. Deep-Research Directory of `13` Datalog Engines (Creators, Countries, Institutions & Live GitHub Activity)

| Engine & Repository | Background & Core Architecture | Key People Involved | Country & Founding Institutions | Last Activity & License |
| :--- | :--- | :--- | :--- | :--- |
| **[Soufflé](https://github.com/souffle-lang/souffle)** | Synthesizes declarative Datalog + algebraic datatypes into parallel OpenMP C++ using specialized Brie/B-tree trie indexes; originally built at Oracle Labs Sydney for billion-tuple static program analysis (DOOP). | Bernhard Scholz, Herbert Jordan, Pavle Subotić | [🇦🇺 Australia](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/au-australia.md)<br>University of Sydney & Oracle Labs Australia | `Active (2026-10)`<br>`UPL-1.0` |
| **[Nemo](https://github.com/knowsys/nemo)** | High-speed in-memory Rust Datalog and existential-rule (chase) engine supporting W3C RDF/SPARQL datatypes, stratified aggregates, and WebAssembly playgrounds; spiritual successor to VLog. | Markus Krötzsch, Alex Ivliev, Stefan Ellmauthaler, Lukas Gerlach | [🇩🇪 Germany](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/de-germany.md)<br>TU Dresden (Knowledge-Based Systems Group) | `Active (2026-11)`<br>`Apache-2.0 / MIT` |
| **[Flix](https://github.com/flix/flix)** | JVM programming language combining Hindley–Milner algebraic effect types with first-class embedded Datalog rules and monotone fixpoint lattice semantics. | Magnus Madsen, Jonathan Lindegaard Starup | [🇩🇰 Denmark](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/dk-denmark.md)<br>Aarhus University | `Active (2026-12)`<br>`Apache-2.0` |
| **[Google Mangle](https://github.com/google/mangle)** | Go deductive database library extending Datalog with aggregation, structured terms, and external data-source joins for SBOM, supply-chain, and Kubernetes security graph reasoning. | Burak Emir & Google Open Source Security Team | [🇨🇭 Switzerland](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/ch-switzerland.md) · [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>Google (Zurich & Open Source Security) | `Active (2026-11)`<br>`Apache-2.0` |
| **[CozoDB](https://github.com/cozodb/cozo)** | Transactional Rust relational-graph-vector (HNSW) database queried via stratified Datalog with built-in graph algorithms (PageRank, shortest path) and time-travel. | Ziyang Hu | [🇬🇧 United Kingdom](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/uk-united-kingdom.md)<br>CozoDB (Cambridge alumni) | `Stable (2024-12)`<br>`MPL-2.0` |
| **[Ascent](https://github.com/s-arash/ascent)** | Procedural-macro Datalog embedded directly in Rust supporting lattices and Bring-Your-Own-Data-Structures (BYODS, including union-find congruence closure). | Arash Sahebolamri, Thomas Gilray, Kristopher Micinski | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>Syracuse University & Univ. of Alabama at Birmingham | `Active (2026-11)`<br>`MIT` |
| **[Crepe](https://github.com/ekzhang/crepe)** | Minimalist zero-overhead Rust procedural macro compiling stratified semi-naive Datalog rules directly into native Rust structs and hash joins. | Eric Zhang | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>Harvard University | `Stable (2025-12)`<br>`MIT` |
| **[Datafrog](https://github.com/rust-lang/datafrog)** | Compact Rust leapfrog-triejoin Datalog kernel designed to power the experimental Polonius alias-based borrow checker inside rustc. | Niko Matsakis, Frank McSherry | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>Rust Project / Mozilla Research | `Active (2026-10)`<br>`MIT / Apache-2.0` |
| **[Differential Dataflow](https://github.com/TimelyDataflow/differential-dataflow)** | Incremental data-parallel engine over partially ordered logical timestamps capable of maintaining recursive Datalog fixpoints under high-rate fact insertions and retractions. | Frank McSherry, Derek Murray, Rebecca Isaacs | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>Microsoft Research Silicon Valley & Materialize | `Active (2026-11)`<br>`MIT` |
| **[AbcDatalog](https://github.com/HarvardPL/AbcDatalog)** | Clean pure-Java open-source implementation of semi-naive, concurrent, and provenance-tracking Datalog evaluators built for research and JVM embedding. | Aaron Bembenek, Stephen Chong | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>Harvard University (Programming Languages Group) | `Stable (2025-08)`<br>`BSD-3-Clause` |
| **[RDFox](https://www.oxfordsemantic.tech/)** | Lock-free parallel main-memory RDF & Datalog engine implementing DRed / Backward-Forward incremental reasoning over OWL 2 RL and SHACL. | Ian Horrocks, Boris Motik, Bernardo Cuenca Grau, Yavor Nenov | [🇬🇧 United Kingdom](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/uk-united-kingdom.md)<br>University of Oxford & Oxford Semantic Technologies (Samsung) | `Active Commercial (2026)`<br>`Commercial` |
| **[DataScript (Datomic-style EAVT)](https://github.com/tonsky/datascript)** | Immutable in-memory Entity-Attribute-Value-Transaction (EAVT) triple store and Datalog query engine for Clojure, ClojureScript, and JS browsers. | Nikita Prokopov (inspired by Rich Hickey's Datomic) | [🇩🇪 Germany](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/de-germany.md) · [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>Open Source (inspired by Cognitect / Nubank Datomic) | `Active (2026-08)`<br>`EPL-1.0` |
| **[Differential Datalog (DDlog)](https://github.com/vmware-archive/differential-datalog)** | Compiler translating rich typed Datalog programs into incremental Differential Dataflow Rust crates for SDN controllers (OVN); archived by VMware in Nov 2022. | Leonid Ryzhyk, Mihai Budiu | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>VMware Research | `Archived (2022-11)`<br>`MIT (Archived)` |

---

## 3. Reference Datalog Specification (`Soufflé` / `Nemo` Transitive Supply-Chain Sanction Audit)

```prolog
.decl supplier_tier(company: symbol, upstream: symbol)
.decl sanctioned(entity: symbol)
.decl tainted_vendor(company: symbol)

// Recursive transitive closure (terminates in PTIME even on cyclic corporate ownership graphs!)
tainted_vendor(X) :- sanctioned(X).
tainted_vendor(X) :- supplier_tier(X, Y), tainted_vendor(Y).

.decl cleared_partner(company: symbol)
// Stratified negation: evaluated deterministically after tainted_vendor saturates
cleared_partner(X) :- supplier_tier(X, _), !tainted_vendor(X).
```

*Run the self-contained naive vs. semi-naive Datalog benchmark (`27.8×` fewer join operations) in [`../examples/symbolic_engines_stdlib_suite.py`](../examples/symbolic_engines_stdlib_suite.py).*

## Primary References
- Serge Abiteboul, Richard Hull, Victor Vianu, *Foundations of Databases*, Addison-Wesley, 1995: http://webdam.inria.fr/Alice/
- Herbert Jordan, Bernhard Scholz, Pavle Subotić, *"Soufflé: On Synthesis of Program Analyzers"*, CAV 2016: https://github.com/souffle-lang/souffle
- Alex Ivliev et al. (Markus Krötzsch group, TU Dresden), *"Nemo: Your Friendly and Versatile Rule Reasoning Toolkit"*, KR 2023 / 2024: https://github.com/knowsys/nemo
