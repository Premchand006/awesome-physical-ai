# MediaTek — NeuroPilot / Genio SDK (NPU in Arm SoC)

> Phone-class SoC technology for robots and drones. MediaTek's **Genio** IoT line brings its smartphone NPUs to embedded boards, and **Genio Pro** (2026) targets robotics directly with ROS 2 support.

| | |
|---|---|
| **Founded / HQ** | 1997 · Hsinchu, Taiwan |
| **Architecture** | Heterogeneous Arm SoC with an 8th-generation MediaTek NPU |
| **Edge flagship** | Genio 720 / 520; **Genio Pro** (2026) |
| **Software stack** | NeuroPilot / Genio SDK |
| **Primary market** | Robots, drones, industrial IoT, smart displays |
| **Strategic edge** | Phone-class SoC integration and cost, with ROS 2 support on Genio Pro |

## History
MediaTek launched the **Genio 720 and 520** generative-AI IoT platforms in Mar 2025 ([MediaTek](https://www.mediatek.com/press-room/mediatek-unveils-genio-720-and-genio-520-iot-platforms-for-generative-ai-applications); [CNX Software, Mar 19, 2025](https://www.cnx-software.com/2025/03/19/mediatek-genio-720-and-520-aiot-socs-target-generative-ai-applications-with-10-tops-ai-accelerator/)). At **Embedded World (Mar 2026)** it added **Genio Pro** for robotics and drones, plus the entry **Genio 420** ([MediaTek](https://www.mediatek.com/press-room/mediatek-adds-new-genio-platforms-to-bring-ai-processing-to-robotics-drones-and-industrial-iot); [Electronics360](https://electronics360.globalspec.com/article/23495/embedded-world-2026-mediatek-unveils-new-iot-processors)).

## Architecture
A conventional heterogeneous Arm SoC: CPU cluster, GPU, ISP and an integrated NPU. Genio Pro supports up to 16 cameras.

## Flagship products (vendor-claimed)
| Product | AI perf | Precision | Notes | Status |
|---|---|---|---|---|
| **Genio 720 / 520** | 10 TOPS (NPU) | precision not stated (some distributor copy says 10 TOPS NPU+CPU+GPU combined — ambiguous) | 2× Cortex-A78 (2.6 / 2.2 GHz) | available (Mar 2025) |
| **Genio Pro** | **>50 TOPS "system-level"** | precision not stated | up to 16 cameras; ROS 2 support | sampling Q1 2026; production slated Q3 2026 (not confirmed reached) |
| **Genio 420** | 7.2 TOPS (NPU) | precision not stated | pin-compatible with 520/720 | sampling Apr 2026 |

## Software stack
NeuroPilot and the Genio SDK; ROS 2 support is advertised for Genio Pro ([MediaTek](https://www.mediatek.com/press-room/mediatek-adds-new-genio-platforms-to-bring-ai-processing-to-robotics-drones-and-industrial-iot)).

## Latest news (2025–2026)
- **Mar 2025:** Genio 720 / 520 launched. *([CNX Software](https://www.cnx-software.com/2025/03/19/mediatek-genio-720-and-520-aiot-socs-target-generative-ai-applications-with-10-tops-ai-accelerator/).)*
- **Mar 2026 (Embedded World):** Genio Pro and Genio 420 announced. *([Electronics360](https://electronics360.globalspec.com/article/23495/embedded-world-2026-mediatek-unveils-new-iot-processors).)*

**Caveat:** "system-level" TOPS sums several engines and states no precision. No independent benchmark was found, and whether Genio Pro reached Q3 2026 production was not confirmed as of Nov 2026.
