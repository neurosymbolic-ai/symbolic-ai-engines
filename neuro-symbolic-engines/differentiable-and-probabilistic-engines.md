# Neuro-Symbolic Differentiable & Probabilistic Logic Engines (`6` Engines): `Scallop`, `DeepProbLog`, `NeurASP`, `LTNtorch`, `PSL/NeuPSL` & `IBM LNN`

[← `Symbolic AI Engines` Master README](../README.md) · [📊 `57`-Engine CSV](../data/symbolic-ai-engines-catalog.csv) · [🏭 `Who Uses Symbolic Engines?`](../adopters-and-projects/who-uses-symbolic-ai-engines.md) · [🌍 `Global AI Nations`](https://github.com/world-ai-observatory/global-ai-nations-scorecard)

While classical symbolic engines operate over discrete truth values or exact algebraic constraints (`Kautz Type 2 & Type 3`), **differentiable and probabilistic neuro-symbolic engines (`Kautz Type 4 & Type 5`)** relax or compile logical proofs into **differentiable computation graphs**—allowing gradients from downstream logical rules to backpropagate directly into upstream PyTorch perception networks.

---

## 1. Deep-Research Directory of `6` Neuro-Symbolic Logic Engines (Creators, Countries, Institutions & Live GitHub Status)

| Engine & Repository | Background & Core Architecture | Key People Involved | Country & Founding Institutions | Last Activity & License |
| :--- | :--- | :--- | :--- | :--- |
| **[Scallop (scallopy)](https://github.com/scallop-lang/scallop)** | Rust semi-naive Datalog compiler equipped with differentiable provenance semirings (difftopkproofs, diffminmaxprob) for end-to-end PyTorch gradient backpropagation. | Mayur Naik, Ziyang Li, Jiani Huang | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>University of Pennsylvania | `Active (2026-06)`<br>`MIT` |
| **[ProbLog 2 & DeepProbLog](https://github.com/ML-KULeuven/deepproblog)** | Extends Prolog with probabilistic facts and neural predicates (nn/4), compiling proof lineages into Sentential Decision Diagrams (SDDs) for exact Weighted Model Counting gradients. | Luc De Raedt, Robin Manhaeve, Angelika Kimmig, Sebastijan Dumančić | [🇧🇪 Belgium](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/be-belgium.md)<br>KU Leuven (DTAI) | `Active (2026-09)`<br>`Apache-2.0` |
| **[NeurASP](https://github.com/azreasoners/NeurASP)** | Couples PyTorch neural perception (`nn` atoms) directly to Potassco Clingo stable-model enumeration, deriving exact semantic probability gradients from valid answer sets. | Joohyung Lee, Zhun Yang, Adam Ishay | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>Arizona State University | `Active (2026-11)`<br>`Source-Available` |
| **[LTNtorch (Logic Tensor Networks)](https://github.com/tommasocarraro/LTNtorch)** | PyTorch Real Logic engine grounding First-Order Logic predicates, connectives, and pMean quantifiers into differentiable sub-symbolic tensor satisfaction losses. | Luciano Serafini, Artur d'Avila Garcez, Samy Badreddine, Tommaso Carraro | [🇮🇹 Italy](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/it-italy.md) · [🇬🇧 United Kingdom](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/uk-united-kingdom.md)<br>Fondazione Bruno Kessler (FBK Trento), Univ. of Padova & City, Univ. of London | `Stable (2024-10)`<br>`MIT` |
| **[PSL & NeuPSL](https://github.com/linqs/psl)** | Probabilistic Soft Logic engine relaxing relational rules via Lukasiewicz t-norms into convex Hinge-Loss Markov Random Fields solved at scale via parallel ADMM. | Lise Getoor, Stephen Bach, Connor Pryor, Eriq Augustine | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)<br>UC Santa Cruz (LINQS Lab) & Brown University | `Stable (2024-05)`<br>`Apache-2.0` |
| **[IBM Logical Neural Networks (LNN)](https://github.com/IBM/LNN)** | 1-to-1 syntax-isomorphic neural logic network propagating open-world [L, U] truth bounds upward and downward with contradiction detection; repo archived by IBM in Sept 2026. | Ryan Riegel, Alexander Gray, Francois Luus, Naweed Khan | [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md) · [🇿🇦 South Africa](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/za-south-africa.md)<br>IBM Research (Yorktown Heights & IBM Research Africa) | `Archived (2026-09)`<br>`Apache-2.0 (Archived)` |

---

## 2. Engineering Trade-Off Matrix: Which Differentiable Logic Formalism Fits?

| Engine | Differentiable Semantics | Exactness vs. Scalability Trade-Off | Maintenance Note (Dec 2026) |
| :--- | :--- | :--- | :--- |
| **`Scallop`** | Provenance semirings (`difftopkproofs`, `diffminmaxprob`) over Rust Datalog | **Scales cleanly (`PTIME` top-$k$ proofs)** while keeping discrete Datalog syntax | Active (`scallop-lang/scallop`, `2026-06`) |
| **`DeepProbLog`** | Exact Sentential Decision Diagram (`SDD`) Weighted Model Counting (`WMC`) | **Exact probabilistic semantics** (`#P`-hard compilation; best on compact proof graphs) | Active (`ML-KULeuven/deepproblog`, `2026-09`) |
| **`NeurASP`** | Exact semantic probability gradients over `Potassco Clingo` answer sets | Supports **non-monotonic defaults & choice rules** (bounded by stable-model count) | Active (`azreasoners/NeurASP`, `2026-11`; source-available) |
| **`LTNtorch`** | Product / Łukasiewicz fuzzy Real Logic tensors (`SatAgg`, `pMeanError`) | ** pure GPU tensor speed (`O(1)` matrix ops)**; loses crisp multi-hop deductive proof trees | Stable (`tommasocarraro/LTNtorch`, `2024-10`) |
| **`PSL / NeuPSL`** | Łukasiewicz Hinge-Loss Markov Random Fields solved via convex ADMM | **Convex polynomial MAP inference** over large relational graphs | Stable (`linqs/psl`, `2024-05`) |
| **`IBM LNN`** | Syntax-isomorphic neurons propagating `[L, U]` open-world bounds | Omnidirectional upward/downward inference + contradiction alerts | **Archived (`IBM/LNN`, `2026-09`)** — prefer [`PyReason`](../planning-and-belief-revision/kleene-k3-and-agm-belief-revision.md) for active `[l, u]` open-world graph deduction |

*For full Python/JVM framework code snippets and orchestration architectures, see companion repository [`neurosymbolic-ai/frameworks-and-architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures).*
