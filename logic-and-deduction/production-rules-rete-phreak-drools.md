# Production Rule Engines (`Rete` & `Phreak`) & JVM Constraint Solvers (`3` Engines): `Apache KIE Drools`, `Timefold` & `NASA CLIPS`

[← `Symbolic AI Engines` Master README](../README.md) · [📊 `57`-Engine CSV](../data/symbolic-ai-engines-catalog.csv) · [🏭 `Who Uses Symbolic Engines?`](../adopters-and-projects/who-uses-symbolic-ai-engines.md) · [🌍 `Global AI Nations`](https://github.com/world-ai-observatory/global-ai-nations-scorecard)

Originating with **Charles Forgy's `Rete` algorithm (1979)** at Carnegie Mellon University ([🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)), forward-chaining production rule engines (`WHEN <conditions> THEN <actions>`) and incremental stream constraint solvers (`Bavet` `ConstraintStreams`) evaluate thousands of stateful business, clinical, and scheduling policies over live application objects in **microseconds**.

---

## 1. Architectural Evolution: `Rete` $\to$ `Drools Phreak` & `Timefold Bavet`

1. **Lazy Goal-Oriented `Phreak` Propagation (`Apache KIE Drools`):** Delays beta-join evaluation until `fireAllRules()`, tracks active rule segments with compact bitmasks, compiles `.drl` rules and **OMG `DMN 1.5` (`FEEL`)** decision tables to native JVM bytecode, and provides built-in **`insertLogical` Justification Truth Maintenance (`JTMS`)**.
2. **Incremental Score Streams (`Timefold Solver`):** Evaluates `100,000+` local-search scheduling moves per second by recomputing only delta tuples in `Bavet` relational networks, returning exact `HardSoftScore` constraint breakdowns.
3. **Ultra-Compact C Embeddability (`NASA CLIPS`):** Built at NASA Johnson Space Center in 1985 (`< 500 KB` ANSI C, Public Domain) for deterministic mission-control and embedded C/C++ rule execution.

---

## 2. Deep-Research Directory of Production Rule & JVM Business Solvers

| Engine & Repository | Background & Core Architecture | Key People Involved | Country & Founding Institutions | Last Activity & License |
| :--- | :--- | :--- | :--- | :--- |
| **[Apache KIE Drools (Phreak & DMN)](https://github.com/apache/incubator-kie)** | Enterprise JVM rule engine evolving Forgy's Rete into lazy segment-bitmask Phreak evaluation, built-in insertLogical JTMS truth maintenance, and OMG DMN 1.5 FEEL decision tables. | Mark Proctor, Mario Fusco, Edson Tirelli, Bob McWhirter | [🇬🇧 United Kingdom](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/uk-united-kingdom.md) · [🇮🇹 Italy](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/it-italy.md) · [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>Apache Software Foundation, Red Hat & IBM | `Active (2026-12)`<br>`Apache-2.0` |
| **[Timefold Solver](https://github.com/TimefoldAI/timefold-solver)** | JVM planning/scheduling solver scoring 100k+ incremental Bavet ConstraintStream moves/sec over plain Java/Kotlin objects with HardSoftScore explainability. | Geoffrey De Smet, Lukáš Petrovický | [🇧🇪 Belgium](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/be-belgium.md)<br>Timefold NV (Ghent; fork/evolution of OptaPlanner) | `Active (2026-12)`<br>`Apache-2.0 (CE) / Commercial (EE)` |
| **[NASA CLIPS](https://www.clipsrules.net/)** | Created at NASA JSC in 1985 to replace Lisp expert shells on flight-mission hardware; <500 KB ANSI C forward-chaining Rete engine still widely embedded in aerospace and C/C++ hosts. | Gary Riley | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>NASA Johnson Space Center (Software Technology Branch) | `Active (v6.4.2)`<br>`Public Domain` |

## Primary References
- Charles L. Forgy, *"Rete: A Fast Algorithm for the Many Pattern/Many Object Pattern Match Problem"*, *Artificial Intelligence* 19(1), 1982.
- Apache KIE (`Drools`, `Kogito` & `DMN`) Repository: https://github.com/apache/incubator-kie
