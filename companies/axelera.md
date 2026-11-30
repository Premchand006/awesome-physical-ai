# Axelera AI — Voyager SDK (Digital In-Memory Computing)

> The cost-to-performance challenger for multi-stream vision. Axelera computes matrix math **inside the memory array** (digital in-memory computing), sidestepping the "memory wall" to deliver high throughput per dollar on dense camera workloads — and since Sep 2026 it ships Europa into enterprise servers.

| | |
|---|---|
| **Founded / HQ** | 2021 · Eindhoven, NL (imec spin-off; Fabrizio Del Maffeo) |
| **Architecture** | **Digital In-Memory Computing (D-IMC)** |
| **Edge flagship** | Metis AIPU (M.2 / PCIe); **Europa** (shipping since Sep 15, 2026; enterprise/DC servers) |
| **Software stack** | **Voyager SDK** (Apache TVM + GStreamer, YAML pipelines) |
| **Primary market** | Multi-stream vision, heavy enterprise edge, enterprise data-center inference |
| **Strategic edge** | Industry-leading cost-to-performance for many concurrent video streams (vendor claim) |

## History
Spun out of imec in 2021, Axelera raised **>$200M** (investors include Samsung) and won a **€61.6M EuroHPC "DARE" grant** for its Titania datacenter chiplet. It is one of Europe's most prominent AI-silicon startups. Europa, announced in Oct 2025 for H1 2026, began shipping on **Sep 15, 2026** ([StorageReview](https://www.storagereview.com/news/axelera-europa-ships-629-tops-at-45w-per-aipu-in-validated-dell-xe5-and-supermicro-servers)).

## Architecture
**Digital In-Memory Computing** performs multiply-accumulate operations within SRAM cells, drastically cutting the data movement that dominates GPU energy use. Unlike analog IMC (EnCharge, Mythic), Axelera's approach is fully *digital*, avoiding analog noise while still beating the memory wall.

## Flagship products (verified)
| Product | AI perf | Precision | Memory | Power | Notes |
|---|---|---|---|---|---|
| **Metis AIPU** | up to 214 TOPS (1-chip) / 856 TOPS (4-chip) | INT8 (~15 TOPS/W claimed) | — | card-level | M.2 / PCIe |
| **Europa AIPU** | 629 TOPS per AIPU | INT8 | 64 GB per AIPU + 128 MB L2 SRAM | 45 W TDP per AIPU | 8 cores + 16 RISC-V vector cores; **shipping since Sep 15, 2026** as the half-height Edge 232p PCIe card and a 4-AIPU server card, validated in Dell XE5 and Supermicro 111AD ([StorageReview](https://www.storagereview.com/news/axelera-europa-ships-629-tops-at-45w-per-aipu-in-validated-dell-xe5-and-supermicro-servers); [Network World](https://www.networkworld.com/article/4222841/axelera-europa-targets-enterprise-data-centers-with-far-more-efficient-ai.html)) |

All figures are vendor-claimed. One outlet's "shipping in volume" description has no published volumes behind it.

## Software stack
**Voyager SDK** — declarative **YAML** pipelines built on **Apache TVM** (compiler) and **GStreamer** (media), with a 50+ model Model Zoo. Repo: [github.com/axelera-ai-hub/voyager-sdk](https://github.com/axelera-ai-hub/voyager-sdk) · software: [axelera.ai/ai-software](https://axelera.ai/ai-software).

## Latest news (2025–2026)
- **Oct 21, 2025:** announced the **Europa AIPU** (629 TOPS, 128 MB SRAM), then promised for H1 2026. *(Business Wire.)*
- 2025: **€61.6M EuroHPC DARE** grant for the Titania datacenter chiplet.
- **Sep 15, 2026:** **Europa shipping** — 629 INT8 TOPS at 45 W TDP and 64 GB memory per AIPU (vendor), in Dell XE5 and Supermicro 111AD validated systems. *([StorageReview](https://www.storagereview.com/news/axelera-europa-ships-629-tops-at-45w-per-aipu-in-validated-dell-xe5-and-supermicro-servers); [DCD](https://www.datacenterdynamics.com/en/news/axelera-ai-launches-europa-chip-makes-hardware-available-in-dell-and-supermicro-servers/).)*

> **Benchmark/claim audit:** Axelera's "industry-leading multi-stream vision" rests on vendor demos (e.g., 24 concurrent YOLOv5 streams on one Metis PCIe card; "16.4 fps/$" on ResNet-50). **HotTech** rankings are vendor-promoted, **Astute Group** is Axelera's distributor, and Axelera's "independent" HTVA performance report was **commissioned by Axelera** ([Axelera](https://axelera.ai/ai-accelerators-for-machine-vision-independent-performance-report)) — none is a neutral benchmark. The one hobbyist reproduction, Mario Bergeron's Hackster "Edge AI Power 4" study, measured **~2,050 FPS on ResNet-50** (vs 3,200 FPS in marketing) and **~270 FPS/W** (vs 614 FPS/W claimed) on Metis M.2 ([Hackster](https://www.hackster.io/AlbertaBeef/edge-ai-power-4-measuring-the-power-of-axelera-metis-84e63f)); these numbers come via search summaries because the page returned HTTP 403 to the research tooling. Treat the cost-to-performance claim as plausible for throughput but unproven for efficiency.
