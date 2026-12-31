
<div align="center" markdown="1">

# Awesome Physical AI Field Guide [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

<img src="physical_ai.jpg" alt="Physical AI: sensor data flowing into an AI brain that drives quadruped robots, drones, a robotic arm, and an autonomous car" width="1024" height="562">


### The companies, chips, and models behind machines that perceive, reason, and act in the physical world.

*A vendor-neutral guide to Physical-AI hardware: 22 company profiles (accelerator specialists and the embedded-SoC makers whose chips ship inside robots), ten architecture categories, comparison tables with shipping status, the VLA, world and world-action models that drive robots, real deployments, and sourced 2025-2026 news. Every vendor-claimed number is labeled as one.*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
<br/>
[![Link Check](https://img.shields.io/github/actions/workflow/status/Premchand006/awesome-physical-ai/link-check.yml?label=links)](https://github.com/Premchand006/awesome-physical-ai/actions/workflows/link-check.yml)
[![Last Commit](https://img.shields.io/github/last-commit/Premchand006/awesome-physical-ai)](https://github.com/Premchand006/awesome-physical-ai/commits)
[![Stars](https://img.shields.io/github/stars/Premchand006/awesome-physical-ai?style=social)](https://github.com/Premchand006/awesome-physical-ai)

</div>

## Start here

- Choosing a board: use the [hardware picker](https://premchand006.github.io/awesome-physical-ai/docs/picker/) for a short list by budget, use case, power and ecosystem, or read the [hardware comparison](hardware-comparison/README.md).
- Running a robot policy on a board: see [measured speeds and who measured them](vla-and-world-models/on-device-benchmarks.md).
- Looking for research: [215 papers by scenario](papers/README.md), with venue, citations and code.
- New to the field: start with the [concepts](concepts/README.md).
- Found a wrong number? [Report it](CONTRIBUTING.md). A link and a date are enough.

---

## Recent updates

- 2026-12-31: [alternatives to Jetson](hardware-comparison/README.md#alternatives-to-jetson) after the July price increase, with current prices.
- 2026-12-29: [robot policy speeds on Jetson boards](vla-and-world-models/on-device-benchmarks.md), and a [checklist for policies that fail on the robot](vla-and-world-models/troubleshooting.md).
- 2026-12-28: [215 papers grouped by scenario](papers/README.md).
- 2026-12-28: Jetson and accelerator prices, after NVIDIA's July 2026 increase.
- 2026-12-13: the [largest funding rounds of 2026](future-and-market/README.md).

The full history is in the [changelog](CHANGELOG.md). The last full review was on 2026-11-30, and specs in this field change every month. Every TOPS figure here is a peak vendor claim at a stated precision unless it is marked otherwise, and INT4, INT8 and FP4 figures are *not* comparable.

## Contents

- [Start here](#start-here)
- [Recent updates](#recent-updates)
- [What this guide covers](#what-this-guide-covers)
- [What is Physical AI?](#what-is-physical-ai)
- [Three market groups](#three-market-groups)
- [Architecture philosophies](#architecture-philosophies)
- [Companies](#companies)
- [Hardware comparison](#hardware-comparison)
- [VLA and world models](#vla-and-world-models)
- [Research papers](#research-papers)
- [Applications](#applications)
- [Future and market](#future-and-market)
- [Renames and deprecations](#renames-and-deprecations)
- [Repository structure](#repository-structure)
- [Contributing](#contributing)
- [Acknowledgements](#acknowledgements)
- [How to cite](#how-to-cite)
- [License](#license)

If you want to know who builds Physical-AI silicon, how the chips differ and which models run on them, start with the [three market groups](#three-market-groups) and the [companies](#companies).

---

## What this guide covers

Vendors in this space quote large TOPS numbers and describe themselves in nearly identical terms. This guide tries to answer the questions a buyer, builder or analyst would ask, with sources:

- How do these chips differ if they all claim huge TOPS (trillions of operations per second)? Mostly in architecture, meaning how each chip moves data between memory and compute. TOPS figures at different precisions (INT4, INT8, FP4) cannot be compared directly. See [architecture philosophies](architecture-philosophies/README.md) and the precision-labeled specs in the [hardware comparison](hardware-comparison/README.md).
- Which companies make Physical-AI chips? Edge specialists such as Hailo, Axelera and SiMa.ai, embedded-SoC makers such as NXP, Texas Instruments and Renesas, and datacenter companies such as NVIDIA, which also sells the Jetson robot modules. Twenty-two [profiles](companies/README.md) cover each company's history, software stack, status and main advantage.
- Which numbers have been checked by someone other than the vendor? Very few. As of Nov 2026, MemryX, Hailo, Axelera Metis, DeepX DX-M1 and Groq have third-party results, listed under [hardware comparison](#hardware-comparison). Everything else is labeled as a vendor claim.
- What changed recently? A separate [renames and deprecations page](https://github.com/Premchand006/awesome-embedded-ai-stack/blob/main/renames-and-deprecations.md) tracks changes such as Hailo moving to Microchip, Groq becoming a cloud provider and Coral becoming open NPU IP.
- Which models run on this hardware? Vision-language-action (VLA) models such as π0.5 and GR00T N1.7 turn camera images and instructions into robot actions, and world models such as NVIDIA Cosmos 3 generate training data for them. See [VLA and world models](vla-and-world-models/README.md).

---

## What is Physical AI?

Physical AI is AI built into machines that perceive, reason about and act in the physical world: robots, autonomous vehicles, drones and industrial automation. Unlike software-only AI, it closes a loop with its environment under real-time, safety-critical constraints, so the model has to run on the machine. The [concepts](concepts/README.md) page has the longer explanation and a [table of key terms](concepts/README.md#key-terms).

Vendors describe building a Physical-AI machine as a "three-computer" workflow:

```mermaid
flowchart LR
    TRAIN["1 - Train\nDGX / cloud GPUs"] --> SIM["2 - Simulate\nOmniverse + Cosmos\nsynthetic data"]
    SIM --> DEPLOY["3 - Deploy\nedge silicon on the robot"]
    DEPLOY -. "real-world data" .-> TRAIN
```

Large models are trained in the cloud, then [world models](vla-and-world-models/README.md) simulate scenes and generate synthetic data, and finally the [VLA policy](vla-and-world-models/README.md) is deployed on [edge silicon](companies/README.md).

---

## Three market groups

Physical-AI chip companies fall into three groups with different goals, power budgets and architectures: on-device edge AI specialists, embedded-SoC incumbents and datacenter companies.

```mermaid
flowchart LR

subgraph E["Edge AI compute (watts)"]
direction TB
H["Hailo (Microchip)"]
S["SiMa.ai"]
AX["Axelera AI"]
Q["Qualcomm"]
IN["Intel"]
BL["Blaize"]
DX["DeepX"]
MX["MemryX"]
MY["Mythic"]
EN["EnCharge"]
AM["Ambarella"]
end

subgraph I["Embedded SoC incumbents (robot-grade)"]
direction TB
NXP["NXP"]
TI["Texas Instruments"]
RE["Renesas"]
AMD["AMD"]
HR["Horizon / D-Robotics"]
RK["Rockchip"]
MT["MediaTek"]
end

P["Model training and optimization"]

subgraph D["Datacenter AI compute (kilowatts)"]
direction TB
NV["NVIDIA"]
GR["Groq"]
TT["Tenstorrent"]
end

E -->|"Edge inference"| P
I -->|"Edge inference"| P
P -->|"Training / fine-tuning"| D
D -.->|"Deploy models"| E
D -.->|"Deploy models"| I
```

- On-device edge AI specialists optimize performance per watt so inference can run inside cameras, robots, cars and PCs.
- Embedded SoC incumbents make the processors robot makers design in for functional safety, long supply life and real-time cores next to the NPU: NXP, TI, Renesas, AMD, Horizon/D-Robotics, Rockchip and MediaTek, plus Google Coral NPU, BrainChip and Black Sesame in the [company index](companies/README.md).
- Datacenter companies train and serve the large models that edge devices end up running.

---

## Architecture philosophies

What really separates these chips is how each one deals with the "memory wall". The full explainer is in [architecture-philosophies](architecture-philosophies/README.md).

| Philosophy | Who | Idea in one line |
|---|---|---|
| Von Neumann / SIMT GPU | NVIDIA | massively parallel threads plus caches; runs anything |
| Heterogeneous NPU SoC | Qualcomm, SiMa.ai, Ambarella, Intel, DeepX, NXP, TI, AMD, Horizon, Rockchip, MediaTek, Black Sesame | matrix engine next to CPU, ISP and real-time cores on one die |
| Structural dataflow | Hailo, MemryX, Blaize, NXP Ara | map layers to physical nodes and stream data on-chip |
| Reconfigurable dataflow | Renesas (DRP-AI) | rewire the accelerator fabric for each layer at run time |
| Digital in-memory (D-IMC) | Axelera | multiply-accumulate inside SRAM (digital) |
| Analog in-memory | EnCharge, Mythic | math in the analog domain, inside the memory array |
| Event-based neuromorphic | BrainChip (Akida) | compute only when input events change |
| Deterministic LPU | Groq | the compiler schedules every operation; no caches |
| RISC-V tensor grid | Tenstorrent | open, programmable RISC-V and matrix cores |
| Open RISC-V NPU IP | Google Coral NPU | royalty-free open NPU design for milliwatt devices |

---

## Companies

Full profiles with verified specs and 2025-2026 news are in [companies/](companies/README.md).

### On-device edge AI specialists
| Brand | Software stack (CUDA equivalent) | Core architecture | Target environment | Main advantage |
|---|---|---|---|---|
| [Hailo (Microchip)](companies/hailo.md) | Hailo AI Software Suite | Structural dataflow NPU | Smart cameras, automotive, retail | High perf/watt for vision; mature tools; Microchip-owned since Sep 2026 |
| [SiMa.ai](companies/sima-ai.md) | Palette + Edgematic (+ Palette Neat) | Heterogeneous MLSoC | Robotics, industrial, defense | Existing C/C++ code and AI on one SoC |
| [Axelera](companies/axelera.md) | Voyager SDK (TVM + GStreamer) | Digital in-memory (D-IMC) | Multi-stream vision, enterprise edge/DC | Low cost per stream when running many streams |
| [Qualcomm](companies/qualcomm.md) | Qualcomm AI Stack / AI Hub | Hexagon NPU | Mobile / PC / automotive / robotics / DC | Same platform across many device types; Dragonwing IQ10 for robots |
| [Blaize](companies/blaize.md) | AI Studio + Picasso | Graph Streaming Processor | Automotive, security, smart city | Programmable graph-native dataflow (under DOJ/SEC inquiry, 2026) |
| [DeepX](companies/deepx.md) | DXNN | Heterogeneous NPU | Robotics, IP cameras, AI PCs | TOPS/watt; "intelligent quantization" |
| [MemryX](companies/memryx.md) | MemryX SDK (open source) | At-memory dataflow | Developer / edge vision | Easiest to adopt; open SDK |
| [Mythic](companies/mythic.md) | Mythic ACE | Analog compute-in-memory | Edge vision, defense | Analog efficiency; weights on-chip |
| [EnCharge](companies/encharge.md) | EnCharge suite | Analog charge-domain IMC | AI PCs, laptops, workstations | ~20× perf/watt (claimed) |
| [Ambarella](companies/ambarella.md) | CVflow / Cooper | CVflow vision SoC | Security cameras, automotive, AMRs | Video and AI in one low-power SoC |
| [Intel](companies/intel.md) | OpenVINO (+ GenAI, NNCF) | Heterogeneous CPU + NPU + iGPU/dGPU | x86 edge servers, AI PCs, embedded | Runs on hardware people already have; mature tools; wide device coverage |

### Embedded SoC incumbents (robot-grade)
All figures are vendor-claimed; none of these parts had an independent hands-on benchmark as of Nov 2026. The full table with status is in the [company index](companies/README.md#embedded-soc-incumbents-robot-grade).

| Brand | Software stack | Core architecture | Target environment | Flagship (vendor) |
|---|---|---|---|---|
| [NXP](companies/nxp.md) | eIQ (+ Ara SDK) | i.MX SoC + Ara discrete NPU (ex-Kinara) | Industrial, robotics, automotive | Ara240 (ex-Ara-2): 40 eTOPS (INT4/INT8/MSFP16), 6-10 W typ |
| [Texas Instruments](companies/texas-instruments.md) | Edge AI Studio / TIDL | C7x DSP + MMA | AMRs, ADAS, cameras | TDA4VM in Amazon Proteus; TDA54-Q1 up to 400 TOPS (precision not stated) |
| [Renesas](companies/renesas.md) | DRP-AI TVM | Reconfigurable DRP-AI3 | Cobots, AGVs, drones | RZ/V2H 8 dense / 80 sparse TOPS (INT8) |
| [AMD](companies/amd.md) | Ryzen AI Software / Vitis AI | x86 + XDNA 2 NPU + iGPU | Humanoids, industrial, automotive | Ryzen AI Embedded P100: 50 NPU TOPS (precision not stated) |
| [Horizon / D-Robotics](companies/horizon-robotics.md) | OpenExplorer + TogetherROS.Bot | Nash BPU + R52+ safety island | Humanoids, quadrupeds (China) | RDK S100P: 128 TOPS INT8-equivalent, $899 |
| [Rockchip](companies/rockchip.md) | RKNN-Toolkit2 / RKLLM | RKNPU SoC + stacked-DRAM co-processor | SBCs, low-cost robots | RK3588 6 TOPS INT8; RK1828 20 TOPS INT8 |
| [MediaTek](companies/mediatek.md) | NeuroPilot / Genio SDK | NPU in Arm SoC | Robots, drones, IIoT | Genio Pro >50 TOPS system-level (precision not stated) |
| [Google Coral NPU](companies/google-coral.md) | IREE / MLIR | Open RISC-V NPU IP | Wearables, ambient sensing | Synaptics SL2610 ≤1 TOPS |
| [BrainChip](companies/brainchip.md) | MetaTF | Event-based neuromorphic | Always-on sensing | AKD1500 ~0.8 TOPS, <300 mW |
| [Black Sesame](companies/black-sesame.md) | not public | NPU SoC / SesameX modules | Humanoids, service robots | Aura 70 TOPS (precision not stated) |

### Datacenter companies
| Brand | Software stack | Core architecture | Target environment | Main advantage |
|---|---|---|---|---|
| [NVIDIA](companies/nvidia.md) | CUDA + TensorRT / JetPack | SIMT GPU + Tensor Cores | Cloud + robotics edge | Owns the whole stack; 2.2M+ developers |
| [Groq](companies/datacenter-context.md) | GroqCompiler | Deterministic LPU | Datacenter LLM inference | Inference cloud; LPU IP licensed to NVIDIA |
| [Tenstorrent](companies/datacenter-context.md) | TT-Metalium / TT-Buda | RISC-V Tensix grid | Datacenter training/inference | Open-source bare-metal kernels |

---

## Hardware comparison

A few flagship parts are below; the full precision-labeled tables and caveats are in [hardware-comparison/](hardware-comparison/README.md). For an interactive short-list, try the [hardware and runtime picker](docs/picker/), which ranks the top three parts by budget, use case, power and ecosystem. Both are generated from one data file: [`data/hardware.yaml`](data/hardware.yaml).

| Company | Flagship | AI perf (vendor) | Precision | Power | Memory |
|---|---|---|---|---|---|
| [NVIDIA](companies/nvidia.md) | Jetson AGX Thor | up to 2,070 TFLOPS | FP4 | 40-130 W | 128 GB |
| [NVIDIA](companies/nvidia.md) | Jetson T3000 (announced; Q1 2027) | 865 TFLOPS (sparse) | FP4 | not confirmed | 32 GB |
| [Hailo (Microchip)](companies/hailo.md) | Hailo-10H | 40 / 20 TOPS | INT4 / INT8 | ~2.5 W | 4-8 GB on-module |
| [Axelera](companies/axelera.md) | Europa (shipping Sep 2026) | 629 TOPS per AIPU | INT8 | 45 W TDP | 64 GB + 128 MB SRAM |
| [Qualcomm](companies/qualcomm.md) | Dragonwing IQ10 ref. design | 700 TOPS | not stated | not published | n/a |
| [Horizon / D-Robotics](companies/horizon-robotics.md) | RDK S100P | 128 TOPS | INT8-equivalent | board ≤150 W supply | 24 GB |
| [EnCharge](companies/encharge.md) | EN100 (M.2; early access) | 200+ TOPS | analog; precision not stated | 8.25 W | 32 GB |
| [SiMa.ai](companies/sima-ai.md) | Modalix | 50 TOPS | BF16 + INT8/16 | <10 W | 8 or 32 GB on the module |
| [Mythic](companies/mythic.md) | M1076 | 25 TOPS | analog | 3 W | 80M weights on-chip |
| [DeepX](companies/deepx.md) | DX-M1 | 25 TOPS | INT8 | 3-5 W | 4 GB LPDDR5 |

> Only MemryX (Phoronix), Hailo-10H and Hailo-8 (CNX Software and many other third parties), Axelera Metis (Hackster: ~270 FPS/W measured vs 614 claimed), DeepX DX-M1 (Hackster) and Groq (~241 tok/s on Llama-2-70B) have independent third-party numbers. The one audited edge result of 2026 was submitted by the vendor: Jetson AGX Thor on the new MLPerf Inference v6.1 Edge Agentic benchmark (Sep 16, 2026), with 52.33 tok/s on Qwen3.6-27B, 6.4× faster than a llama.cpp run on the same hardware ([NVIDIA Technical Blog](https://developer.nvidia.com/blog/tensorrt-edge-llm-completes-the-mlperf-edge-agentic-benchmark-6-4x-faster-on-jetson-agx-thor/)). Everything else is vendor-claimed.

---

## VLA and world models

The software "brain" of Physical AI, covered in full in [vla-and-world-models/](vla-and-world-models/README.md).

- Vision-Language-Action (VLA) models turn camera images and instructions into robot actions: RT-2, OpenVLA (7B, open), π0 / π0.5 (Apache-2.0 via openpi; the newer π0.6 and π0.7 are closed and served through the Pi API), SmolVLA (450M), NVIDIA Isaac GR00T N1.7 (Apr 2026, the first GR00T licensed for commercial use), and the closed Gemini Robotics 2 / 2.5 and Figure Helix 2.5.
- World foundation models simulate reality and generate synthetic training data. NVIDIA Cosmos 3 (Jun 1, 2026) merges the former Predict, Transfer and Reason families into one open model; Google's Genie 4 is in research preview.
- World-action models, new in 2026, predict future video and actions together: NVIDIA GR00T 2 (Nov 2026), FastWAM, LingBot-VA.
- [LeRobot](https://github.com/huggingface/lerobot) from Hugging Face is the open library that brings policies, datasets and checkpoints together (v0.6.0, Jul 2026, added world-model policies).

---

## Research papers

[papers/](papers/README.md) lists 215 papers by scenario, 100 of them from 2026. Each entry shows the venue or award, citation count, a one-line summary and a link to the code if there is any.

| If you work on | Go to |
|---|---|
| Robot arms and hands | [general-purpose manipulation](papers/README.md#general-purpose-manipulation), [dexterous hands and touch](papers/README.md#dexterous-hands-and-touch) |
| Factories and warehouses | [factory, assembly and warehouse](papers/README.md#factory-assembly-and-warehouse) |
| Humanoids and legged robots | [humanoids](papers/README.md#humanoids), [legged robots](papers/README.md#legged-robots-and-rough-terrain) |
| Vehicles, drones and mobile robots | [driving](papers/README.md#autonomous-driving), [drones](papers/README.md#drones), [navigation](papers/README.md#indoor-and-outdoor-navigation) |
| Surgery, care and farming | [surgery and care](papers/README.md#surgery-and-care), [agriculture](papers/README.md#agriculture) |
| Fitting a model on a Jetson or other edge chip | [running models on the robot](papers/README.md#running-models-on-the-robot) |
| Choosing or testing a policy | [evaluation](papers/README.md#evaluation-and-benchmarks), [safety](papers/README.md#safety-security-and-failure-modes) |

---

## Applications

The full table is in [applications/](applications/README.md).

| Vertical | What Physical AI does | Status (Nov 2026) and named source |
|---|---|---|
| Humanoid robots | manipulation, locomotion, VLA policies | pilot: Figure 03 at BMW Spartanburg (Jun 2026, no robot count disclosed) |
| AMRs and logistics | warehouse navigation, picking | deployed at scale: Amazon's 1M+ robots (Jul 2025) |
| Manufacturing | defect detection, predictive maintenance | deployed at scale: IFR counts 5.08M industrial robots in operation (Sep 2026) |
| Automotive | perception, ADAS, robotaxis, autonomous trucking | deployed at scale: Waymo 500k+ paid rides per week (Q1 2026) |
| Drones | delivery, inspection, mapping | deployed at scale: Walmart 1M drone deliveries (May 2026) |
| Healthcare and surgical | surgical robotics, monitoring | deployed at scale: 12,094 da Vinci systems (Sep 2026) |
| Smart cities and security | video analytics, anomaly detection | steady (not re-assessed in 2026) |

---

## Future and market

Why many people see this as the next big growth area, with caveats, in [future-and-market/](future-and-market/README.md).

- The argument: foundation models, simulation and edge compute became good enough at the same time, which opens a path to general-purpose robots ("the ChatGPT moment for robotics", in NVIDIA's CES 2025 keynote).
- Market size estimates differ by more than 10× because analysts define the market differently, from ~$0.89B to ~$81B for 2025. Quote the range with scope, source and year, and compare it with measured data: IFR counted 603,307 industrial robots installed in 2025 and 5.08M in operation ([IFR, Sep 24, 2026](https://ifr.org/ifr-press-releases/five-million-robots-now-operate-in-factories-globally)).
- Robotics venture funding reached a record $18.8B in H1 2026, more than the $15B raised in all of 2025 ([Crunchbase News, Jun 22, 2026](https://news.crunchbase.com/robotics/startup-venture-funding-surges-2026-data/)), and more of it is going to robot foundation-model companies. The largest confirmed rounds of 2026, from Prometheus ($12B) and Atoms ($1.7B) down to Rhoda AI ($450M), add up to about $29B. The sourced table is in [future-and-market](future-and-market/README.md#largest-physical-ai-rounds-of-2026-jan-1-to-dec-13).

---

## Renames and deprecations

Names and products that changed in 2024-2026, so you don't act on old information. The full page lives in the companion repo: [renames and deprecations](https://github.com/Premchand006/awesome-embedded-ai-stack/blob/main/renames-and-deprecations.md).

| If a source says... | Today it is... | Source |
|---|---|---|
| "Hailo (independent)" | Microchip's Hailo (acquisition closed Sep 21, 2026) | [Microchip](https://ir.microchip.com/news-events/press-releases/detail/1415/microchip-technology-completes-acquisition-of-hailo) |
| "Groq (independent)" / "NVIDIA Groq" | Groq Inc. is an inference cloud; NVIDIA licensed the LPU IP and hired the team (Dec 2025; reported $17-20B; DOJ probe reported Sep 2026; how to describe the deal is disputed) | [Bloomberg](https://www.bloomberg.com/news/articles/2026-11-06/neocloud-groq-aims-to-double-value-to-8-billion-amid-ai-selloff) |
| "Blaize, the startup" | public company (NASDAQ: BZAI), under DOJ/SEC inquiry since mid-2026 | [SEC 8-K](https://www.sec.gov/Archives/edgar/data/0001871638/000187163826000063/blz-20261005.htm) |
| "buy a Coral / Edge TPU" | the status of legacy Edge TPU boards is unclear; the Coral name now refers to Coral NPU, open RISC-V NPU IP (Oct 2025). For a drop-in accelerator, Hailo (now Microchip) is the usual substitute. | [Google Developers Blog](https://developers.googleblog.com/introducing-coral-npu-a-full-stack-platform-for-edge-ai/) |
| "Raspberry Pi AI Kit" | AI HAT+ / AI HAT+ 2 (Hailo, now Microchip) | n/a |
| "TensorFlow Lite" | LiteRT | n/a |
| "AI Edge Torch" | LiteRT Torch | [GitHub](https://github.com/google-ai-edge/litert-torch) |
| "TensorRT Model Optimizer" | NVIDIA Model Optimizer (renamed Dec 8, 2025) | [GitHub](https://github.com/NVIDIA/Model-Optimizer) |
| "OpenVINO Model Optimizer" | OVC + `optimum-intel` | n/a |
| "Cosmos Predict 2.5 / Transfer 2.5 (latest)" | Cosmos 3 (Jun 1, 2026) | [GitHub](https://github.com/nvidia-cosmos/cosmos-predict2.5) |
| "GR00T N1.5 in LeRobot" | GR00T N1.7 (LeRobot v0.6.0) | [HF blog](https://huggingface.co/blog/lerobot-release-v060) |
| "ROS 2 Jazzy is the current LTS" | Lyrical Luth (released May 22, 2026; LTS to May 2031); Kilted reaches end of life in Nov 2026 | [ROS Discourse](https://discourse.openrobotics.org/t/ros-2-lyrical-luth-released/55021) |
| "Foxglove Studio (open source)" | repo archived; use the Foxglove SDK | [GitHub](https://github.com/foxglove/foxglove-sdk) |
| "tinyML Foundation" | EDGE AI Foundation | [edgeaifoundation.org](https://www.edgeaifoundation.org) |

---

## Repository structure

```text
awesome-physical-ai/
├── concepts/                  # what Physical AI is; the three-computer workflow
├── architecture-philosophies/ # 10 categories: SIMT, NPU SoC, dataflow, DRP, IMC, neuromorphic, LPU, RISC-V
├── companies/                 # 22 profiles + Groq/Tenstorrent context + master tables
├── hardware-comparison/       # side-by-side specs with status, vendor vs independent benchmarks
├── vla-and-world-models/      # VLAs with licenses, Cosmos 3, world-action models, LeRobot
├── papers/                    # 215 papers by scenario, with venue, citations and code
├── applications/              # use cases by vertical with deployment status
├── future-and-market/         # growth case; sourced market ranges; funding; milestones
└── awesome-resources/         # curated links (SDKs, papers, robot learning, benchmarks)
```

The renames and deprecations page is kept in one place, in the companion repo: [awesome-embedded-ai-stack/renames-and-deprecations.md](https://github.com/Premchand006/awesome-embedded-ai-stack/blob/main/renames-and-deprecations.md).

### Sections
- [Concepts](concepts/README.md): vocabulary and the three-computer workflow.
- [Architecture philosophies](architecture-philosophies/README.md): how the chips differ.
- [Companies](companies/README.md): 22 profiles and the comparison tables.
- [Hardware comparison](hardware-comparison/README.md): precision-labeled spec tables.
- [VLA and world models](vla-and-world-models/README.md): the models that drive robots.
- [Papers](papers/README.md): research papers by scenario.
- [Applications](applications/README.md): deployments by vertical.
- [Future and market](future-and-market/README.md): the growth case and the numbers.
- [Awesome resources](awesome-resources/README.md): the curated link list.

---

## Contributing

This guide stays accurate only if people correct it. You do not need to set anything up:

- [Report a wrong or outdated fact](https://github.com/Premchand006/awesome-physical-ai/issues/new?template=correction.yml)
- [Suggest a paper or a missing code link](https://github.com/Premchand006/awesome-physical-ai/issues/new?template=paper.yml), including your own
- [Share a speed measurement](https://github.com/Premchand006/awesome-physical-ai/issues/new?template=benchmark.yml) from a board you have
- [Suggest a resource](https://github.com/Premchand006/awesome-physical-ai/issues/new?template=resource.yml)

Looking for something small to do? The [good first issues](https://github.com/Premchand006/awesome-physical-ai/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) each say what is needed and when it is done, and none of them need any setup.

Prefer to edit directly? Small pull requests of one line are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) shows which file to change.

In short: cite a primary source with a date, label vendor claims, state the precision of any TOPS figure, and stay vendor-neutral.

In a field that moves this fast, fixing an outdated number is the most useful thing you can do.

---

## Acknowledgements

Thanks to [Pzalms](https://github.com/Pzalms), who added the AX Engine SGLang entry ([#6](https://github.com/Premchand006/awesome-physical-ai/pull/6)). People whose corrections or additions are merged are credited here.

Made in the tradition of the [Awesome](https://awesome.re) lists and with help from the edge-AI and robotics communities. All product names and trademarks belong to their owners. This is an independent, vendor-neutral resource, and every figure is either sourced or labeled as a vendor claim.

If the guide is useful to you, a star helps other people find it.

## How to cite

If you reference this guide in a paper, report or article, use GitHub's "Cite this repository" button (from [CITATION.cff](CITATION.cff)), or:

> Premchand006. *Physical AI Field Guide: a vendor-neutral guide to Physical-AI hardware, VLA models, and world models.* GitHub, 2026. <https://github.com/Premchand006/awesome-physical-ai>

## License

Prose and tables: CC BY 4.0. Code and snippets: MIT. See [LICENSE](LICENSE).
