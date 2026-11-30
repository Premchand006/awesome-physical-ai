# Qualcomm — AI Hub / AI Stack (Hexagon NPU)

> The generalist that scales **horizontally** across billions of consumer devices — phones, PCs and cars — and, since 2026, a direct robotics and industrial play through the **Dragonwing IQ10** platform, while also pushing into the data center.

| | |
|---|---|
| **Founded / HQ** | 1985 · San Diego, CA |
| **Architecture** | Heterogeneous Hexagon NPU (scalar + vector + tensor) |
| **Edge flagship** | Snapdragon (mobile / PC / automotive) + **Dragonwing IQ10** (robotics / humanoids) + Dragonwing IQ-series (industrial) |
| **Software stack** | Qualcomm AI Stack / **Qualcomm AI Hub** (QNN, LiteRT, ONNX RT); ROS 2 support on IQ10 |
| **Primary market** | Mobile, PC, automotive, robotics/industrial — now data center |
| **Strategic edge** | Total integration across consumer scale; 150+ optimized models one click away |

## History
Qualcomm built modern mobile (Snapdragon SoCs, modems), then layered AI on top via the **Hexagon** DSP/NPU. The **Qualcomm AI Hub** (2024→) turned that into a developer funnel: pick a model, get it optimized for a target Snapdragon device, deploy. At **CES 2026** it introduced a "full suite of robotics technologies" headed by the **Dragonwing IQ10** processor for industrial AMRs and full-size humanoids ([Qualcomm newsroom, Jan 2026](https://www.qualcomm.com/news/releases/2026/01/qualcomm-introduces-a-full-suite-of-robotics-technologies-power); [DIGITIMES](https://www.digitimes.com/news/a20260106VL206/2026-ces-2026-ces-processor-qualcomm-robotics.html)).

## Architecture
The **Hexagon NPU** is heterogeneous — scalar, vector, and tensor units (a 12+8+1-style configuration) supporting INT2/4/8/16 and FP8/16. It is a Von Neumann design tuned for transformer and CNN inference at mobile power.

## Flagship products (verified)
| Product | Role | Notes |
|---|---|---|
| **Snapdragon (Hexagon NPU)** | mobile/PC/auto edge inference | INT2–16, FP8/16 |
| **Dragonwing IQ10 Robotics Reference Design** | robot / humanoid "brain" | **700 TOPS (vendor; precision not stated)**; 18-core Oryon CPU, multi-core NPU, Adreno GPU; native GMSL2, Ethernet, EtherCAT, CAN-FD; ROS 2; early access Jun 2026, commercial availability Sep 2026 ([HotHardware](https://hothardware.com/news/qualcomm-unveils-dragonwing-iq10); [IT Brief](https://itbrief.co.uk/story/qualcomm-unveils-dragonwing-iq10-robotics-reference-design)) |
| **Dragonwing Q-2390 / IQ-2390** | industrial edge AI | introduced at IFA, Sep 2026 ([Robotics 24/7](https://www.robotics247.com/article/qualcomm-introduces-dragonwing-q-2390-and-iq-2390-processors)) |
| **AI200** | data-center inference (2026) | 768 GB LPDDR/card; 160 kW racks; 2026 shipment status not re-verified |
| **AI250** | data-center inference (2027) | near-memory compute; vendor-claimed >10× effective bandwidth |

IQ10 power is not published, and its TOPS precision has not been confirmed from a Qualcomm datasheet.

## Software stack
**Qualcomm AI Hub** hosts **150+ pre-optimized models** with export to **QNN**, **LiteRT**, or **ONNX Runtime**; the IQ10 reference design adds ROS 2 support and lifecycle management via AI Hub. Docs: [docs.qualcomm.com](https://docs.qualcomm.com/) · [aihub.qualcomm.com](https://aihub.qualcomm.com/).

## Latest news (2025–2026)
- **Oct 27, 2025:** Qualcomm announced **AI200 (2026)** and **AI250 (2027)** data-center inference accelerators; the stock rose ~20% on the news. Saudi Arabia's **HUMAIN** committed 200 MW of deployments from 2026. *(Qualcomm newsroom; DCD; Tom's Hardware.)*
- Qualcomm agreed to acquire **Alphawave** (~$2.4B) to bolster data-center connectivity IP *(closing not re-verified as of Nov 2026)*.
- **Jan 2026 (CES):** **Dragonwing IQ10** robotics processor introduced. *([Qualcomm newsroom](https://www.qualcomm.com/news/releases/2026/01/qualcomm-introduces-a-full-suite-of-robotics-technologies-power).)*
- **Jun 1, 2026 (Computex):** **IQ10 Robotics Reference Design**; early-access partners include NEURA Robotics, Advantech and Booster. Commercial availability followed in **Sep 2026**. *([HotHardware](https://hothardware.com/news/qualcomm-unveils-dragonwing-iq10); [IT Brief](https://itbrief.co.uk/story/qualcomm-unveils-dragonwing-iq10-robotics-reference-design).)*
- **Sep 2026 (IFA):** **Dragonwing Q-2390 / IQ-2390** industrial edge-AI processors. *([Robotics 24/7](https://www.robotics247.com/article/qualcomm-introduces-dragonwing-q-2390-and-iq-2390-processors).)*

**Caveat:** the 700 TOPS IQ10 figure is a vendor platform number with no stated precision and no independent benchmark; it is not comparable to Jetson FP4 TFLOPS or INT8 TOPS from other vendors. AI200/AI250 are data-center parts.
