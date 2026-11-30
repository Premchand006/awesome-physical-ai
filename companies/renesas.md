# Renesas — DRP-AI (dynamically reconfigurable processor)

> The reconfigurable-accelerator incumbent. Renesas's RZ/V MPUs put vision AI and real-time robot control on one low-power chip, using a **dynamically reconfigurable processor (DRP-AI)** instead of a fixed NPU.

| | |
|---|---|
| **Founded / HQ** | 2002 (current form from the 2010 NEC Electronics merger) · Tokyo, Japan |
| **Architecture** | **DRP-AI3 dynamically reconfigurable processor** + Arm application and real-time cores |
| **Edge flagship** | RZ/V2H |
| **Software stack** | DRP-AI TVM / Renesas AI SDK |
| **Primary market** | Cobots, AGVs, drones, AI cameras, driver monitoring |
| **Strategic edge** | Vision AI plus real-time control on one low-power MPU |

## History
Renesas announced the **RZ/V2H** on **Mar 4, 2024** as a single-chip MPU for next-generation robotics vision and real-time control ([Renesas](https://www.renesas.com/en/about/newsroom/renesas-unveils-powerful-single-chip-rzv2h-mpu-next-gen-robotics-vision-ai-and-real-time-control); [CNX Software](https://www.cnx-software.com/2024/03/04/renesas-rz-v2h-cortex-a55-r8-m33-mpu-80-tops-ai-accelerator-robotics-autonomous-applications/)), and extended the line with the mid-class **RZ/V2N**, in mass production from **March 2025** ([Renesas](https://www.renesas.com/en/about/newsroom/renesas-extends-mid-class-ai-processor-line-rzv2n-integrating-drp-ai-accelerator-smart-factories-and)).

## Architecture
**DRP-AI** reconfigures its compute fabric per layer at run time rather than using a fixed systolic array — a distinct philosophy this guide lists as **reconfigurable dataflow**. Its headline numbers rely on **pruning/sparsity**, so the dense and sparse figures differ by 10×. The RZ/V2H adds a second DRP for OpenCV and robot-dynamics acceleration.

## Flagship products (vendor-claimed)
| Product | AI perf | Precision | CPU | Notes | Status |
|---|---|---|---|---|---|
| **RZ/V2H** | **8 TOPS dense / 80 TOPS sparse** | INT8 (sparse figure is pruning-dependent) | 4× Cortex-A55 @1.8 GHz + 2× Cortex-R8 @800 MHz + Cortex-M33 | ~10 TOPS/W claimed; cobots, AGVs, drones | available |
| **RZ/V2N** | 15 "pruned" TOPS | precision not stated in coverage | no R8 cores | ~10 TOPS/W claimed; DMS, mobile robots, AI cameras | mass production since Mar 2025 ([Hackster](https://www.hackster.io/news/renesas-announces-the-rz-v2n-a-15-pruned-tops-energy-efficient-chip-for-edge-ai-and-computer-vision-69a0c88c6a02)) |

No absolute power figure in watts was found for either part, only the TOPS/W claim. No 2026 successor was found.

## Software stack
DRP-AI TVM (an Apache TVM-based compiler flow) and the Renesas AI SDK for compiling models to DRP-AI ([Renesas](https://www.renesas.com/en/about/newsroom/renesas-unveils-powerful-single-chip-rzv2h-mpu-next-gen-robotics-vision-ai-and-real-time-control)).

## Latest news (2024–2026)
- **Mar 4, 2024:** RZ/V2H announced. *([CNX Software](https://www.cnx-software.com/2024/03/04/renesas-rz-v2h-cortex-a55-r8-m33-mpu-80-tops-ai-accelerator-robotics-autonomous-applications/).)*
- **Mar 2025:** RZ/V2N in mass production.
- No 2026 RZ/V announcement was found as of Nov 2026.

**Caveat:** sparse/pruned TOPS are **not comparable** to dense INT8 TOPS; no independent benchmark of DRP-AI3 was found as of Nov 2026.
