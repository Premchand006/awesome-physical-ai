# Texas Instruments — Edge AI Studio / TIDL (C7x DSP + MMA "C7 NPU")

> The functional-safety incumbent. TI's AM6xA and TDA4 vision processors pair real-time and safety cores with a DSP-plus-matrix accelerator — and **Amazon's Proteus warehouse robot runs on a TI TDA4VM**, the clearest production-robot proof point in this guide.

| | |
|---|---|
| **Founded / HQ** | 1930 (as Geophysical Service Inc.) · Dallas, Texas |
| **Architecture** | Heterogeneous SoC with a **C7x DSP + matrix-multiply accelerator (MMA)**, branded "C7 NPU" on TDA5 |
| **Edge flagship** | AM6xA (AM62A / AM68A / AM69A), TDA4 family; **TDA5** (TDA54-Q1) announced CES 2026 |
| **Software stack** | Edge AI Studio / TIDL (TI Deep Learning) in the Processor SDK |
| **Primary market** | AMRs, ADAS, smart cameras |
| **Strategic edge** | Functional safety and long-life supply; proven in Amazon Proteus |

## History
TI launched the **AM6xA** vision-processor family on **Mar 15, 2023**, naming robotics among its targets ([TI newsroom](https://www.ti.com/about-ti/newsroom/news-releases/2023/2023-03-15-ti-unlocks-scalable-edge-ai-performance-in-smart-camera-applications-with-new-vision-processor-family.html)). Its **TDA4VM** powers Amazon's Proteus autonomous warehouse robot ([TI app note SBAA733, Jul 2025](https://www.ti.com/lit/sbaa733)). At **CES 2026** it unveiled the **TDA5** automotive family ([TI via Nasdaq, Jan 2026](https://www.nasdaq.com/press-release/ti-accelerates-shift-toward-autonomous-vehicles-expanded-automotive-portfolio-2026-01)).

## Architecture
TI's accelerator is a **C7x DSP with a matrix-multiply accelerator**, sitting beside Arm application cores, real-time cores and an ISP. This guide classifies it under the heterogeneous NPU SoC family, with the note that the AI engine is DSP-derived rather than a fixed-function NPU.

## Flagship products (vendor-claimed)
| Product | AI perf | Precision | Notes | Status |
|---|---|---|---|---|
| **AM62A** | 1–2 TOPS class (AM62A3 = 1 TOPS) | precision not stated in source | low-power cameras | available |
| **AM68A** | up to 8 TOPS | precision not stated in source | multi-camera | available |
| **AM69A** | 32 TOPS | precision not stated in source (verify against datasheet) | 1–12 cameras; robotics | available |
| **TDA4VM / TDA4 family** | up to ~32 TOPS (top part) | precision not stated in source | used in Amazon Proteus | available ([TDA4VM](https://www.ti.com/product/TDA4VM)) |
| **TDA5 family (TDA54-Q1 first)** | 10 → 1,200 TOPS across the family; up to **400 TOPS per device** | **precision not stated** | 5 nm automotive process; up to 4× C7 NPUs; >24 TOPS/W claimed; C7 NPU claimed up to 12× prior-gen AI compute at similar power | TDA54-Q1 sampling to select automotive customers by end-2026; datasheet "advance information" ([TDA54-Q1](https://www.ti.com/product/TDA54-Q1)) |

## Software stack
TI's **Edge AI Studio** and the **TIDL** compiler/runtime ship within the Processor SDK; a TDA54 SDK is available for the new family ([TI via Nasdaq](https://www.nasdaq.com/press-release/ti-accelerates-shift-toward-autonomous-vehicles-expanded-automotive-portfolio-2026-01)).

## Latest news (2025–2026)
- **Jul 2025:** TI application note documents TDA4VM in **Amazon Proteus**. *([TI SBAA733](https://www.ti.com/lit/sbaa733).)*
- **Jan 2026 (CES):** **TDA5** family announced (10–1,200 TOPS, precision not stated); TDA54-Q1 samples to select customers by end-2026. *([TI via Nasdaq](https://www.nasdaq.com/press-release/ti-accelerates-shift-toward-autonomous-vehicles-expanded-automotive-portfolio-2026-01); [EE Power](https://eepower.com/news/texas-instruments-intros-new-soc-family-at-ces-to-scale-automotive-ai/).)*
- No 2026 AM6xA-specific announcement was found; whether TDA54-Q1 samples have shipped was not confirmed as of Nov 2026.

**Caveat:** all TOPS figures are vendor claims and none states precision in the sources reviewed. No independent benchmark or MLPerf edge submission was found as of Nov 2026.
