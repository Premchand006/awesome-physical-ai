# Black Sesame Technologies — SesameX robot modules (automotive NPU SoCs)

> A Chinese automotive-SoC maker repurposing its chips for robots. **SesameX** modules span service robots to humanoids, and the **Huashan A2000** family claims up to 1,000 TOPS for VLA and world-model workloads.

| | |
|---|---|
| **Founded / HQ** | 2016 · Wuhan, China (Hong Kong-listed) |
| **Architecture** | Heterogeneous NPU SoC ("Jiushao" NPU on A2000) packaged as SesameX robot modules |
| **Edge flagship** | SesameX Kalos / Aura / Liora modules; Huashan A2000 family |
| **Software stack** | proprietary toolchain (name not confirmed in sources reviewed) |
| **Primary market** | Humanoids, service robots, automotive |
| **Strategic edge** | Automotive-grade silicon repurposed for robots, with a full module ladder |

## History
Black Sesame launched the **SesameX** robot platform in **Nov 2025** ([TMTPost, Nov 21, 2025](https://en.tmtpost.com/post/7775480)). In **Jan 2026** it raised ~$69M in strategic funding from Wuyuefeng Capital for edge-AI and embodied-intelligence M&A ([TMTPost, Jan 9, 2026](https://en.tmtpost.com/news/7836792)). It then completed the **Eeasy Tech** acquisition (announced Jul 13, 2026) and plans a 2–10 TOPS chip family ([Gasgoo](https://autonews.gasgoo.com/articles/icv/black-sesame-technologies-completes-eeasy-tech-acquisition-to-strengthen-edge-ai-portfolio-2077269641779789825)).

## Architecture
The A2000 family's **Jiushao NPU** is described as designed for VLA and world-model workloads ([SMM/Metal.com](https://news.metal.com/newscontent/103113841/Black-Sesame-Technologies-unveils-Huashan-A2000-chip-platform-for-next-gen-AI-models)). Architectural details beyond that were not found; this guide classifies it as a heterogeneous NPU SoC.

## Flagship products (vendor-claimed)
| Product | AI perf | Precision | Target | Status |
|---|---|---|---|---|
| **SesameX Kalos** | ≤48 TOPS | precision not stated | service robots | announced Nov 2025 |
| **SesameX Aura** | 70 TOPS | precision not stated | multi-task robots | deploying (per vendor) |
| **SesameX Liora** | reported as **600 or 700 TOPS** (sources conflict) | precision not stated | humanoids | announced |
| **Huashan A2000 (N/L/U/X)** | up to 1,000 TOPS single-chip | precision not stated | VLA / world models | status unclear |

Sources: [TMTPost](https://en.tmtpost.com/post/7775480); [KrASIA](https://kr-asia.com/pulses/158520); [SMM/Metal.com](https://news.metal.com/newscontent/103113841/Black-Sesame-Technologies-unveils-Huashan-A2000-chip-platform-for-next-gen-AI-models).

## Latest news (2025–2026)
- **Nov 2025:** SesameX robot platform launched. *([TMTPost](https://en.tmtpost.com/post/7775480).)*
- **Jan 2026:** ~$69M strategic funding (Wuyuefeng Capital). *([TMTPost](https://en.tmtpost.com/news/7836792).)*
- **Jul 2026:** Eeasy Tech acquisition completed. *([Gasgoo](https://autonews.gasgoo.com/articles/icv/black-sesame-technologies-completes-eeasy-tech-acquisition-to-strengthen-edge-ai-portfolio-2077269641779789825).)*

**Caveat:** no Black Sesame figure states precision, the toolchain is not publicly documented in English, and no independent benchmark was found as of Nov 2026.
