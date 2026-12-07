# Automated Planning (`STRIPS` & `PDDL` — `3` Ecosystems): `Fast Downward`, `Unified Planning` & `VAL`

[← `Symbolic AI Engines` Master README](../README.md) · [📊 `57`-Engine CSV](../data/symbolic-ai-engines-catalog.csv) · [🏭 `Who Uses Symbolic Engines?`](../adopters-and-projects/who-uses-symbolic-ai-engines.md) · [🌍 `Global AI Nations`](https://github.com/world-ai-observatory/global-ai-nations-scorecard)

Descending from **Richard Fikes & Nils Nilsson's `STRIPS` (1971, SRI International)** and **Drew McDermott's `PDDL` (1998, Yale University)**, classical and numeric planners search an explicit transition system $(\mathcal{S}, s_0, \mathcal{G}, \mathcal{A})$ where every action declares formal **`preconditions`**, **`add` effects**, and **`delete` effects**—solving tasks like [`Mystery Blocksworld`](https://github.com/neurosymbolic-ai/reasoning-datasets-and-benchmarks) where pure LLMs collapse below `5%`.

---

## 1. Deep-Research Directory of `PDDL` Planners & Validators

| Engine & Repository | Background & Core Architecture | Key People Involved | Country & Founding Institutions | Last Activity & License |
| :--- | :--- | :--- | :--- | :--- |
| **[Fast Downward](https://github.com/aibasel/downward)** | IPC-winning C++ classical PDDL planning system translating multi-valued SAS+ tasks into Landmark-Cut, FF, and merge-and-shrink heuristic A*/GBFS searches. | Malte Helmert, Gabriele Röger, Florian Pommerening, Jendrik Seipp | [🇨🇭 Switzerland](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/ch-switzerland.md) · [🇩🇪 Germany](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/de-germany.md) · [🇸🇪 Sweden](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/se-sweden.md)<br>University of Basel, Univ. of Freiburg & Linköping University | `Active (2026-11)`<br>`GPL-3.0-or-later` |
| **[Unified Planning (AIPlan4EU)](https://github.com/aiplan4eu/unified-planning)** | Vendor-neutral Python planning SDK unifying Fast Downward, ENHSP (numeric), Tamer (temporal), Aries (HTN), and plan validators behind one typed API. | Andrea Micheli, Alessandro Valentini, Paolo Traverso | [🇮🇹 Italy](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/it-italy.md) · [🇪🇺 European Union](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/eu27-european-union-eu27.md)<br>Fondazione Bruno Kessler (FBK Trento) & Horizon 2020 AIPlan4EU Consortium | `Active (2026-11)`<br>`Apache-2.0` |
| **[VAL (IPC PDDL Validator)](https://github.com/KCL-Planning/VAL)** | Official International Planning Competition C++ PDDL validator checking classical, numeric, durative, and continuous-process plans in linear time with exact failure diagnostics. | Derek Long, Maria Fox, Richard Howey | [🇬🇧 United Kingdom](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/uk-united-kingdom.md)<br>King's College London & University of Strathclyde | `Stable IPC Standard (2021-10)`<br>`BSD-3-Clause` |

## Primary References
- Malte Helmert, *"The Fast Downward Planning System"*, *JAIR* 26, 191–246, 2006: https://github.com/aibasel/downward
- Subbarao Kambhampati et al., *"LLMs Can't Plan, But Can Help Planning in LLM-Modulo Frameworks"*, ICML 2024: https://arxiv.org/abs/2402.01817
