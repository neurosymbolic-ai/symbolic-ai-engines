# Description Logics, `OWL 2`, `RDF` & `W3C SHACL` (`6` Engines): `ELK`, `Openllet/HermiT`, `Jena`, `RDF4J`, `pySHACL` & `TopBraid`

[← `Symbolic AI Engines` Master README](../README.md) · [📊 `57`-Engine CSV](../data/symbolic-ai-engines-catalog.csv) · [🏭 `Who Uses Symbolic Engines?`](../adopters-and-projects/who-uses-symbolic-ai-engines.md) · [🌍 `Global AI Nations`](https://github.com/world-ai-observatory/global-ai-nations-scorecard)

Enterprise semantic architectures rely on pairing **Open-World ontology inference (`OWL 2` Description Logics)**—where missing triples imply *unknown* facts and drive taxonomic classification (`SNOMED CT`)—with **Closed-World shape validation (`W3C SHACL`)**, where missing required attributes or out-of-range units trigger immediate pre-commit `sh:ValidationResult` rejections.

---

## 1. `OWL 2` (`Open-World`) vs. `W3C SHACL` (`Closed-World`)

| Dimension | `OWL 2` Description Logics (`EL`, `RL`, `SROIQ(D)`) | `W3C SHACL` (Shapes Constraint Language) |
| :--- | :--- | :--- |
| **World Assumption** | **Open-World (`OWA`):** Missing `hasLicense` does not fail `minCardinality 1`; reasoner infers an unnamed license exists. | **Closed-World (`CWA`):** Missing `hasLicense` on a `Physician` node immediately fails validation. |
| **Best Engineering Fit** | Subsumption & equivalence classification across `360k+` biomedical/industrial concepts (`OWL 2 EL` in `< 1 s`). | Transactional pre-execution payload gating over symbolized `JSON-LD` / `RDF` graphs (`ShaclSail`, `pySHACL`). |

---

## 2. Deep-Research Directory of `6` OWL, RDF & SHACL Engines

| Engine & Repository | Background & Core Architecture | Key People Involved | Country & Founding Institutions | Last Activity & License |
| :--- | :--- | :--- | :--- | :--- |
| **[ELK Reasoner](https://github.com/liveontologies/elk-reasoner)** | Consequence-based parallel polynomial-time OWL 2 EL classifier capable of classifying 360,000+ SNOMED CT clinical concepts in under one second. | Yevgeny Kazakov, Markus Krötzsch, František Simančík, Ian Horrocks | [🇩🇪 Germany](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/de-germany.md) · [🇬🇧 United Kingdom](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/uk-united-kingdom.md)<br>Ulm University, TU Dresden & University of Oxford | `Stable (2024-07)`<br>`Apache-2.0` |
| **[Openllet (Pellet) & HermiT](https://github.com/Galigator/openllet)** | Full SROIQ(D) OWL 2 DL tableau and hypertableau reasoners checking global ontology consistency, SWRL rules, and datatype restrictions. | Evren Sirin, Bijan Parsia (Pellet); Boris Motik, Ian Horrocks (HermiT) | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md) · [🇬🇧 United Kingdom](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/uk-united-kingdom.md) · [🇫🇷 France](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/fr-france.md)<br>Univ. of Maryland, Univ. of Oxford & Openllet Maintainers | `Active (2025-08)`<br>`AGPL-3.0 / Apache-2.0` |
| **[Apache Jena (OWL Rules & SHACL)](https://github.com/apache/jena)** | Foundational Java Semantic Web framework providing TDB2 RDF storage, ARQ SPARQL 1.1, hybrid forward-RETE / backward-tabled OWL rules, and W3C SHACL validation. | Brian McBride, Dave Reynolds, Andy Seaborne | [🇬🇧 United Kingdom](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/uk-united-kingdom.md)<br>HP Labs Bristol & Apache Software Foundation | `Active (2026-12)`<br>`Apache-2.0` |
| **[Eclipse RDF4J (ShaclSail)](https://github.com/eclipse-rdf4j/rdf4j)** | Enterprise Java RDF framework featuring transactional ShaclSail validation that validates only affected delta subgraphs prior to ACID commit. | Arjohn Kampman, Jeen Broekstra, Håvard M. Ottestad | [🇳🇱 Netherlands](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/nl-netherlands.md) · [🇳🇴 Norway](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/no-norway.md) · [🇧🇬 EU/Bulgaria](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/eu27-european-union-eu27.md)<br>Aduna, Eclipse Foundation & Ontotext (Graphwise) | `Active (2026-12)`<br>`EDL-1.0 (BSD-3)` |
| **[pySHACL](https://github.com/RDFLib/pySHACL)** | Pure-Python W3C SHACL Core + SHACL-SPARQL + SHACL Advanced Features validator over RDFLib JSON-LD and Turtle graphs. | Ashley Sommer, Nicholas Car | [🇦🇺 Australia](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/au-australia.md)<br>CSIRO Land & Water and KurrawongAI | `Active (2026-10)`<br>`Apache-2.0` |
| **[TopBraid SHACL API](https://github.com/TopQuadrant/shacl)** | Reference JVM W3C SHACL validation and SHACL-AF rule-inference implementation written by W3C SHACL specification co-editor Holger Knublauch over Apache Jena. | Holger Knublauch (W3C SHACL Co-Editor) | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md) · [🇦🇺 Australia](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/au-australia.md)<br>TopQuadrant | `Active (2026-06)`<br>`Apache-2.0` |

## Primary References
- Franz Baader, Ian Horrocks, Carsten Lutz, Uli Sattler, *An Introduction to Description Logic*, Cambridge University Press, 2017.
- Yevgeny Kazakov, Markus Krötzsch, František Simančík, *"The Incredible ELK"*, *J. Automated Reasoning* 53(1), 2014.
- Companion Industry Ontology Catalog: [`neurosymbolic-ai/ontologies-and-schemas`](https://github.com/neurosymbolic-ai/ontologies-and-schemas).
