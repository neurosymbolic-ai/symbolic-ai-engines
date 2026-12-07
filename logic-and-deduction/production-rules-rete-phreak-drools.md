# Production Rule Engines (`Rete` & `Phreak`): `Apache KIE Drools`, `DMN 1.5`, and `CLIPS`

[← `Symbolic AI Engines` Master README](../README.md) · [📊 Engine Comparison CSV](../data/symbolic-ai-engines-matrix.csv) · [🔎 Stage 1: `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)

**Forward-chaining Production Rule Systems** (`WHEN <conditions> THEN <actions>`) evaluate thousands of business, clinical, underwriting, and compliance policies incrementally over mutating in-memory objects in **microseconds**.

---

## 1. From Forgy's `Rete` (1979) to `Drools Phreak`

1. **Alpha & Beta Discrimination Networks:** Object-type and single-attribute filters (`debtToIncome > 0.43`) are shared in an **Alpha Network**, while multi-object joins are cached in **Beta Memories**—avoiding redundant re-evaluation of unchanged facts on every transaction.
2. **`Phreak` Goal-Oriented Lazy Propagation (`Apache KIE Drools 10`):** Classical `Rete` eagerly propagates partial matches through every join node on `insert()`. `Phreak` delays beta-network evaluation until `fireAllRules()`, using compact segment/rule bitmasks to evaluate only rules whose segments are fully populated, and compiles `.drl` rules + **OMG `DMN 1.5` (`FEEL`)** decision tables directly into native JVM bytecode (`Executable Model`).
3. **Built-In Logical Insertions (`insertLogical`):** Integrates a Justification Truth Maintenance System (`JTMS`) directly into working memory: when a supporting premise fact is retracted or modified, all logically derived facts vanish automatically.

---

## 2. Leading Engines
- **[Apache KIE Drools](https://github.com/apache/incubator-kie-drools)** (Apache 2.0, pure Java / Quarkus / GraalVM native-image ready, typed `RuleUnitData` isolation, OMG `DMN` compliance).
- **[NASA CLIPS](https://www.clipsrules.net/)** (Public Domain / ANSI C forward-chaining `Rete` engine embeddable in `< 500 KB`).

## Primary References
- Charles L. Forgy, *"Rete: A Fast Algorithm for the Many Pattern/Many Object Pattern Match Problem"*, *Artificial Intelligence* 19(1), 1982.
- Apache KIE Drools Documentation (`Phreak` & Rule Units): https://docs.drools.org/
