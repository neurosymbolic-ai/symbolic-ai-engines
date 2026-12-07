# Description Logics, `OWL 2`, `RDF`, and `SHACL`: Open-World Reasoning vs. Closed-World Validation

[← `Symbolic AI Engines` Master README](../README.md) · [📊 Engine Comparison CSV](../data/symbolic-ai-engines-matrix.csv) · [🔎 Stage 1: `AI Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)

A classic pitfall in enterprise knowledge engineering is confusing **Open-World ontology inference (`OWL 2` / Description Logics)** with **Closed-World data validation (`W3C SHACL`)**. Understanding both—and choosing polynomial profiles (`OWL 2 EL` / `OWL 2 RL`) over `N2EXPTIME`-complete full `OWL 2 DL`—is essential for scalable semantic architectures.

---

## 1. Crucial Distinction: `OWL` (`Open-World`) vs. `SHACL` (`Closed-World`)

| Property | `OWL 2` / Description Logics (`SROIQ(D)`, `EL`, `RL`) | `W3C SHACL` (Shapes Constraint Language) |
| :--- | :--- | :--- |
| **World Assumption** | **Open-World Assumption (`OWA`):** Missing triple `hasLicense` does *not* violate `cardinality >= 1`—the reasoner simply infers an unnamed license must exist! | **Closed-World Assumption (`CWA`):** Missing `hasLicense` on a `Physician` node **immediately triggers a `sh:ValidationResult` violation**! |
| **Unique Name Assumption** | **No (`UNA` absent):** Two IRIs may refer to the same entity unless `owl:differentFrom` is asserted. | **Yes (by IRI / literal identity)** across concrete graph nodes. |
| **Primary Engineering Role** | **Taxonomic subsumption, class equivalence & implicit triple inference** (`SNOMED CT` `350k+` clinical concepts classified in `< 1 s` via `OWL 2 EL`). | **Pre-commit schema, cardinality, regex, datatype & `SPARQL` invariant gating** over `RDF` / `JSON-LD` payloads. |

---

## 2. Complexity Profiles & Flagship Reasoners / Triple Stores

- **`OWL 2 EL` (`PTIME`-complete subsumption):** Powers **`SNOMED CT`** and Gene Ontology via **[ELK Reasoner](https://github.com/liveontologies/elk-reasoner)** (Apache 2.0).
- **`OWL 2 RL` (`PTIME` rule-materializable):** Compiles directly into **Datalog** rules (`RDFox`, `Graphwise/GraphDB`, `Oracle RDF`).
- **`OWL 2 DL` (`N2EXPTIME`-complete tableau):** **[HermiT](http://www.hermit-reasoner.com/)** (hypertableau) and **[Openllet](https://github.com/Galigator/openllet)** for expressive ontology consistency debugging.
- **`SHACL` Validators & Enterprise Triple Stores:** **[pySHACL](https://github.com/RDFLib/pySHACL)**, **Apache Jena `SHACL`**, **Eclipse RDF4J**, **[AllegroGraph](https://allegrograph.com/)**, **[Stardog](https://www.stardog.com/)**, and **[Graphwise](https://graphwise.ai/)**.

## Primary References
- Franz Baader, Ian Horrocks, Carsten Lutz, Uli Sattler, *An Introduction to Description Logic*, Cambridge University Press, 2017.
- W3C Recommendation — **Shapes Constraint Language (`SHACL`)**: https://www.w3.org/TR/shacl/
- Companion Industry Ontology & `SHACL` Catalog: https://github.com/neurosymbolic-ai/ontologies-and-schemas
