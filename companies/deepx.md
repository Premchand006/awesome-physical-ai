# DeepX — DXNN SDK (heterogeneous edge NPU)

> A fast-rising Korean NPU startup chasing "GPU-level accuracy at a fraction of the power" for robots, cameras, and AI PCs.

| | |
|---|---|
| **Founded / HQ** | 2018 · South Korea (fabless; Lokwon Kim) |
| **Architecture** | Heterogeneous NPU |
| **Edge flagship** | DX-M1 (DX-M2 design complete, first silicon due Mar 2027) |
| **Software stack** | **DXNN** SDK; OpenVINO integration under an MOU with Intel Korea (Nov 2026) |
| **Primary market** | Robotics, IP cameras, AI PCs, edge servers |
| **Strategic edge** | High TOPS-per-watt with "intelligent quantization" preserving accuracy |

## History
Founded in 2018, DeepX moved from prototypes to **mass production around April 2026** and reported more than **30 clients** in Apr 2026 ([Seoul Economic Daily, Apr 15, 2026](https://en.sedaily.com/technology/2026/04/15/deepx-secures-over-30-clients-aims-to-lead-koreas-physical)). It is **exploring a KOSDAQ listing** — the Korea Exchange was courting it in May 2026 ([Seoul Economic Daily, May 14, 2026](https://en.sedaily.com/finance/2026/05/14/korea-exchange-intensifies-push-to-attract-ai-firms-to)) — but **no underwriter appointment or listing filing was found as of Nov 2026**. (An earlier version of this profile cited a 2026 IPO at ~KRW 1T; its only traceable source appeared unreliable, so that figure has been dropped.) It featured prominently at **CES 2026** (booth #8945) alongside NVIDIA, Samsung, and Qualcomm.

## Architecture
A heterogeneous NPU paired with **IQ8 "intelligent quantization"**, which DeepX claims recovers near-FP32 accuracy at INT8 — addressing the usual accuracy hit of edge quantization.

## Flagship products (verified)
| Product | AI perf | Power | Form factor | Notes |
|---|---|---|---|---|
| **DX-V1** | sub-1 W vision | <1 W | embedded | single-camera |
| **DX-V3** | multi-camera | 1–3 W | embedded | |
| **DX-M1** | 25 TOPS (INT8) | 3–5 W | M.2 2280 | IQ8 quantization |
| **DX-H1** | server-class | higher | card | data-center edge |
| **DX-M2** | no TOPS or precision published | ~5 W target (LLM/VLM workloads) | — | design complete Nov 2026; Samsung 2 nm; first silicon Mar 2027 |

Vendor Model Zoo cites 3,523 FPS MobileNetV2, 1,186 FPS ResNet50, 366 FPS YOLOv8L. The Radxa **AICore DX-M1** module is listed at ~$187.

**DX-M2 timing (sources conflict):** Bloomberg (Nov 13, 2026) reports a >$100M program with first silicon by Mar 2027 and customer evaluations and mass manufacturing in **2028** ([Bloomberg](https://www.bloomberg.com/news/articles/2026-11-13/deepx-bets-100-million-on-new-ai-chip-using-samsung-technology)); a BigGo summary gives samples in Q2 2027 and **initial volume in Q4 2027**, with full mass production in 2028 ([BigGo Finance](https://finance.biggo.com/news/cf11447e-b8d0-4c0a-810d-c179b0f7bbc9)). Plan for a late-2027-to-2028 window.

## Software stack
**DXNN** SDK and Model Zoo. GitHub: [github.com/DEEPX-AI](https://github.com/DEEPX-AI). An **OpenVINO integration** (model conversion, runtime compatibility) is planned under the Nov 12, 2026 MOU with Intel Korea.

## Latest news (2025–2026)
- **CES 2026:** partner Sixfab's ALPON X5 gateway (DX-M1) won a CES Best of Innovation award.
- **~Apr 2026:** mass production began.
- **Apr 14, 2026:** joint development with **Hyundai Motor Group** on generative-AI robots.
- **Apr 15, 2026:** DeepX reported 30+ clients. *([Seoul Economic Daily](https://en.sedaily.com/technology/2026/04/15/deepx-secures-over-30-clients-aims-to-lead-koreas-physical).)*
- **Nov 12, 2026:** MOU with **Intel Korea** to integrate the DeepX NPU into OpenVINO, plus a three-way MOU with KTNF and Intel Korea for on-prem inference servers. *([BigGo Finance](https://finance.biggo.com/news/cf11447e-b8d0-4c0a-810d-c179b0f7bbc9).)*
- **Nov 13, 2026:** **DX-M2 design complete** and handed to Samsung Foundry (2 nm). *([Bloomberg](https://www.bloomberg.com/news/articles/2026-11-13/deepx-bets-100-million-on-new-ai-chip-using-samsung-technology).)*

**Caveat:** FPS and accuracy figures are vendor-sourced. A hobbyist power study of DX-M1 exists ([Hackster "Edge AI Power 5"](https://www.hackster.io/AlbertaBeef/edge-ai-power-5-measuring-the-power-efficiency-of-deepx-07b1ea)), but its numbers could not be retrieved for this review, and no MLPerf edge submission from DeepX was found.
