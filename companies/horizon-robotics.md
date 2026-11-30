# Horizon Robotics / D-Robotics — OpenExplorer + TogetherROS.Bot (Nash BPU)

> The most direct Jetson alternative from China. Horizon's robotics spin-off **D-Robotics** sells RDK boards that put a Nash BPU and a **Cortex-R52+ real-time safety domain** on one SoC — compute and motor control together for humanoids and quadrupeds.

| | |
|---|---|
| **Founded / HQ** | Horizon Robotics 2015 · Beijing, China; **D-Robotics** is its robotics spin-off |
| **Architecture** | Heterogeneous SoC with **Nash BPU** + Cortex-A78AE cluster + **Cortex-R52+ lockstep MCU domain** |
| **Edge flagship** | RDK S100 / **RDK S100P** |
| **Software stack** | **OpenExplorer** toolchain (.hbm models) + **TogetherROS.Bot** on ROS 2 Humble; RDK OS (Ubuntu 22.04) |
| **Primary market** | Humanoids, quadrupeds, AMRs (China focus) |
| **Strategic edge** | 128 INT8-equivalent TOPS plus real-time control on one SoC, at a dev-kit price below Jetson Thor |

## History
D-Robotics ("DiGua Robotics") spun out of Horizon Robotics to bring its automotive SoCs to robots. In Jul 2025 it partnered with five automotive Tier-1 suppliers to build robot controllers and billed the RDK S100 as the industry's first single-SoC "computation-control integrated" robot dev kit ([Gasgoo](https://autonews.gasgoo.com/articles/icv/70038259)).

## Architecture
The S100-series SoC runs perception and VLA-style models on the **Nash BPU** while a separate **Cortex-R52+** cluster (lockstep + split-lock) handles real-time control — the same "brain plus spinal cord" split that robot OEMs otherwise build from a Jetson and an external MCU.

## Flagship products (vendor-claimed)
| Product | AI perf | Precision | CPU | Memory | Price | Status |
|---|---|---|---|---|---|---|
| **RDK S100** | 80 TOPS | INT8 | — | 12 GB LPDDR5 | — | available ([D-Robotics](https://en.d-robotics.cc/rdks100); [DFRobot](https://www.dfrobot.com/product-3167.html)) |
| **RDK S100P** | **128 TOPS** | **INT8-equivalent** | 6× Cortex-A78AE @2.0 GHz + 4× Cortex-R52+ @1.2 GHz | 24 GB LPDDR5 (96-bit, 6400 Mbps) | **$899** (DFRobot) / $999.99 (Waveshare) | available (Aug 2026) |

The RDK S100P also has a Mali-G78AE GPU and takes a 12–20 V input; the board supports up to 150 W (90 W adapter), which is a supply envelope, not measured SoC power ([CNX Software, Aug 31, 2026](https://www.cnx-software.com/?p=176441)).

## Software stack
**OpenExplorer** compiles models to Horizon's .hbm format; **TogetherROS.Bot** layers robot middleware on ROS 2 Humble; RDK OS is based on Ubuntu 22.04 ([CNX Software](https://www.cnx-software.com/?p=176441)).

## Latest news (2025–2026)
- **Jul 2025:** D-Robotics partners with five automotive Tier-1s on robot controllers. *([Gasgoo](https://autonews.gasgoo.com/articles/icv/70038259).)*
- **Aug 31, 2026:** **RDK S100P** reviewed by CNX Software at $899. *([CNX Software](https://www.cnx-software.com/?p=176441).)*

**Caveat:** CNX notes the S100P's TOPS are **not comparable to NVIDIA's** figures, and no benchmarks were reported. The ecosystem is China-focused; check English documentation and export availability for your market. No independent benchmark was found as of Nov 2026.
