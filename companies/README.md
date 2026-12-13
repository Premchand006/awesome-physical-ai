# Companies and products

Physical-AI silicon, company by company. Each profile covers the company's history, architecture, flagship products with verified specs, its software stack (the "CUDA equivalent"), target market, main advantage, and sourced 2025-2026 news. Every vendor-claimed number is labeled as such.

> How to read the spec tables: every TOPS figure is a peak vendor claim at a stated precision. INT4, INT8 and FP4 numbers are not directly comparable, and "eTOPS", "sparse TOPS" and "system TOPS" are not comparable to dense INT8 TOPS. Only a few parts have independent third-party benchmarks (noted inline). See [../hardware-comparison/README.md](../hardware-comparison/README.md) for a side-by-side view. Profiles were last reviewed on 2026-11-30.

## Three groups in the market

The field splits into accelerator specialists, the embedded-SoC incumbents that ship inside many robots, and the datacenter companies that train and serve the models:

```mermaid
flowchart TB
    subgraph EDGE["On-device edge AI specialists (watts)"]
        H[Hailo / Microchip] & S[SiMa.ai] & AX[Axelera] & Q[Qualcomm] & IN[Intel] & BL[Blaize] & DX[DeepX] & MX[MemryX] & MY[Mythic] & EN[EnCharge] & AM[Ambarella]
    end
    subgraph EMB["Embedded SoC incumbents (robot-grade)"]
        NXP[NXP] & TI[Texas Instruments] & RE[Renesas] & AMD[AMD] & HR[Horizon / D-Robotics] & RK[Rockchip] & MT[MediaTek] & CO[Google Coral NPU] & BC[BrainChip] & BS[Black Sesame]
    end
    subgraph DC["Datacenter companies (kilowatts)"]
        NV[NVIDIA] & GR[Groq] & TT[Tenstorrent]
    end
    EDGE -. "deploy trained models" .- DC
    EMB -. "deploy trained models" .- DC
```

## Architectures in brief
The main difference between these chips is how each one handles the math (details in [../architecture-philosophies/README.md](../architecture-philosophies/README.md)):

- Von Neumann / SIMT GPU: NVIDIA. Massively parallel threads, with data moved through caches to the cores.
- Heterogeneous NPU SoC: Qualcomm, SiMa.ai, Ambarella, Intel, DeepX, NXP (i.MX), Texas Instruments (C7x DSP + MMA), AMD (XDNA 2 AI Engine tiles), Horizon / D-Robotics, Rockchip, MediaTek, Black Sesame. Matrix engines next to CPUs, ISPs and real-time cores.
- Structural dataflow: Hailo, MemryX, Blaize, NXP Ara (ex-Kinara). Network layers are mapped to physical nodes and activations stream on-chip.
- Reconfigurable dataflow: Renesas (DRP-AI). The accelerator fabric is reconfigured for each layer at run time.
- Digital in-memory computing (D-IMC): Axelera. Matrix math inside SRAM cells, in the digital domain.
- Analog in-memory computing: EnCharge (charge-domain), Mythic (flash). Math in the analog domain, with all weights on-chip.
- Event-based neuromorphic: BrainChip (Akida). Computes only when input events change.
- Deterministic LPU: Groq. The compiler schedules every operation; no caches or branch prediction.
- RISC-V tensor grid: Tenstorrent. Programmable RISC-V and matrix cores with open bare-metal kernels.
- Open RISC-V NPU IP: Google Coral NPU. An Apache-2.0 vector and matrix NPU design licensed to chipmakers.

## Comparison tables

### On-device edge AI specialists
| Brand | Software stack (CUDA equivalent) | Core architecture | Target environment | Main advantage |
|---|---|---|---|---|
| [Hailo (Microchip)](hailo.md) | Hailo AI Software Suite | Structural dataflow NPU | Smart cameras, automotive, retail | High perf/watt for vision; mature tools; Microchip-owned since Sep 2026 |
| [SiMa.ai](sima-ai.md) | Palette + Edgematic (+ Palette Neat) | Heterogeneous MLSoC | Robotics, industrial, defense | Legacy C/C++ + AI on one SoC |
| [Axelera](axelera.md) | Voyager SDK (TVM + GStreamer) | Digital in-memory (D-IMC) | Multi-stream vision, enterprise edge/DC | Cost-to-performance for many streams |
| [Qualcomm](qualcomm.md) | Qualcomm AI Stack / AI Hub | Hexagon NPU | Mobile / PC / automotive / robotics / DC | Horizontal scale across devices; Dragonwing IQ10 for robots |
| [Blaize](blaize.md) | AI Studio + Picasso | Graph Streaming Processor | Automotive, security, smart city | Programmable graph-native dataflow (company under DOJ/SEC inquiry, 2026) |
| [DeepX](deepx.md) | DXNN | Heterogeneous NPU | Robotics, IP cameras, AI PCs | TOPS/watt; "intelligent quantization" |
| [MemryX](memryx.md) | MemryX SDK (open source) | At-memory dataflow | Developer / edge vision | Easiest to adopt; open SDK |
| [Mythic](mythic.md) | Mythic ACE | Analog compute-in-memory | Edge vision, defense, automotive | Analog efficiency; weights on-chip |
| [EnCharge](encharge.md) | EnCharge suite | Analog charge-domain IMC | AI PCs, laptops, workstations | ~20× perf/watt (claimed) |
| [Ambarella](ambarella.md) | CVflow / Cooper | CVflow vision SoC | Security cameras, automotive, AMRs | Video + AI in one low-power SoC |
| [Intel](intel.md) | OpenVINO (+ GenAI, NNCF) | Heterogeneous CPU + NPU + iGPU/dGPU | x86 edge servers, AI PCs, embedded | Runs on hardware people already have; mature tools; wide device coverage |

### Embedded SoC incumbents (robot-grade)
These are the vendors robot makers design in for functional safety, long supply life and real-time cores beside the NPU. Every figure below is vendor-claimed; none of these parts had an independent hands-on benchmark as of Nov 2026.

| Brand | Software stack | Core architecture | Target environment | Flagship, perf (vendor) | Status (Nov 2026) |
|---|---|---|---|---|---|
| [NXP](nxp.md) | eIQ (Neutron NPU + Ara SDK) | Heterogeneous i.MX SoC + discrete dataflow DNPU | Industrial, robotics, automotive | Ara240 (ex-Ara-2): 40 eTOPS (INT4/INT8/MSFP16; not comparable to dense INT8), 6-10 W typ | Available; NXP 16 GB M.2 module Active |
| [Texas Instruments](texas-instruments.md) | Edge AI Studio / TIDL | C7x DSP + MMA ("C7 NPU") | AMRs, ADAS, cameras | AM69A 32 TOPS; TDA54-Q1 up to 400 TOPS/device (precision not stated for either) | AM6xA available; TDA54 sampling by end-2026 |
| [Renesas](renesas.md) | DRP-AI TVM / AI SDK | Reconfigurable dataflow (DRP-AI3) | Cobots, AGVs, drones | RZ/V2H 8 dense / 80 sparse TOPS (INT8) | Available |
| [AMD](amd.md) | Ryzen AI Software / Vitis AI | x86 + XDNA 2 AI Engine tiles + RDNA iGPU | Humanoids, industrial, automotive | P100: 50 NPU TOPS (precision not stated); 80 "system" TOPS on 8-12-core parts | 4-6-core launched Jan 2026; 8-12-core shipments expected Jul 2026 |
| [Horizon / D-Robotics](horizon-robotics.md) | OpenExplorer + TogetherROS.Bot | Nash BPU SoC + R52+ safety island | Humanoids, quadrupeds (China) | RDK S100P 128 TOPS INT8-equivalent, 24 GB, $899 | Available |
| [Rockchip](rockchip.md) | RKNN-Toolkit2 / RKLLM | RKNPU SoC + 3D-stacked-DRAM co-processor | SBCs, low-cost robots | RK3588 6 TOPS INT8; RK1828 20 TOPS INT8 | Available (RK182x B2B) |
| [MediaTek](mediatek.md) | NeuroPilot / Genio SDK | NPU in Arm SoC | Robots, drones, IIoT | Genio Pro >50 TOPS system-level (precision not stated) | Production slated Q3 2026 (unconfirmed) |
| [Google Coral NPU](google-coral.md) (+ Synaptics) | IREE/MLIR + LiteRT | Open RISC-V vector + matrix NPU IP | Wearables, ambient sensing | SL2610 ≤1 TOPS (int8/16, FP16/BF16) | GA planned Q2 2026 (unconfirmed) |
| [BrainChip](brainchip.md) | MetaTF | Event-based neuromorphic | Always-on sensing, retrofit | AKD1500 ~0.8 TOPS, <300 mW (bit-width not stated) | Shipping (M.2 $129, PCIe $149) |
| [Black Sesame](black-sesame.md) | toolchain name not found | NPU SoC / SesameX modules | Humanoids, service robots | Aura 70 TOPS; Huashan A2000 up to 1,000 TOPS (precision not stated) | Aura deploying (vendor); A2000 unclear |

### Datacenter companies
| Brand | Software stack | Core architecture | Target environment | Main advantage |
|---|---|---|---|---|
| [NVIDIA](nvidia.md) | CUDA + TensorRT / JetPack | SIMT GPU + Tensor Cores | Cloud + robotics edge | Owns the whole stack; 2.2M+ developers |
| [Groq](datacenter-context.md) | GroqCompiler | Deterministic LPU | Datacenter LLM inference | Inference cloud; LPU IP licensed to NVIDIA |
| [Tenstorrent](datacenter-context.md) | TT-Metalium / TT-Buda | RISC-V Tensix grid | Datacenter training/inference | Open-source bare-metal kernels |

> Context only, Tesla AI5: Tesla's in-house AI5 chip is captive to Optimus humanoids and Tesla's own systems, has no public TOPS figure, and coverage conflicts on its process node (2 nm vs 3 nm) and volume date. Musk has said it will be made at both Samsung and TSMC ([Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/musk-confirms-tesla-ai5-and-ai6-will-be-made-at-samsung-and-tsmc)). It is not a purchasable part, so it is not in the tables.

## Profiles
Edge specialists: [Hailo (Microchip)](hailo.md) · [SiMa.ai](sima-ai.md) · [Axelera](axelera.md) · [Qualcomm](qualcomm.md) · [Intel](intel.md) · [Blaize](blaize.md) · [DeepX](deepx.md) · [MemryX](memryx.md) · [Mythic](mythic.md) · [EnCharge](encharge.md) · [Ambarella](ambarella.md)

Embedded SoC incumbents: [NXP](nxp.md) · [Texas Instruments](texas-instruments.md) · [Renesas](renesas.md) · [AMD](amd.md) · [Horizon Robotics / D-Robotics](horizon-robotics.md) · [Rockchip](rockchip.md) · [MediaTek](mediatek.md) · [Google Coral NPU](google-coral.md) · [BrainChip](brainchip.md) · [Black Sesame](black-sesame.md)

Datacenter and context: [NVIDIA](nvidia.md) · [Groq and Tenstorrent](datacenter-context.md)

Next: side-by-side specs in [hardware-comparison](../hardware-comparison/README.md), or the models these chips run in [vla-and-world-models](../vla-and-world-models/README.md).
