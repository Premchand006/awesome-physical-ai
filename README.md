
<div align="center">

# Physical AI Field Guide [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

<img src="physical_ai.jpg" alt="Physical AI: sensor data flowing into an AI brain that drives quadruped robots, drones, a robotic arm, and an autonomous car" width="1024" height="562">


### The companies, chips, and models building machines that perceive, reason, and act in the physical world.

*A vendor-neutral field guide to the Physical-AI hardware landscape: **22 company profiles** (accelerator specialists *and* the embedded-SoC incumbents that ship inside robots), a **10-way architecture-philosophy taxonomy**, **status-labeled comparison tables**, the **VLA, world-foundation and world-action models** that drive modern robots, real **applications**, and the **2025–2026 news** — with every vendor-claimed number labeled as such, so it reads like a reference, not a brochure.*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
<br/>
[![Link Check](https://img.shields.io/github/actions/workflow/status/Premchand006/awesome-physical-ai/link-check.yml?label=links)](https://github.com/Premchand006/awesome-physical-ai/actions/workflows/link-check.yml)
[![Last Commit](https://img.shields.io/github/last-commit/Premchand006/awesome-physical-ai)](https://github.com/Premchand006/awesome-physical-ai/commits)
[![Stars](https://img.shields.io/github/stars/Premchand006/awesome-physical-ai?style=social)](https://github.com/Premchand006/awesome-physical-ai)

</div>

---

> [!NOTE]
> **Content last reviewed: 2026-11-30** (see [CHANGELOG](CHANGELOG.md)). **Specs and corporate status in this field change monthly.** Every TOPS figure here is a **peak vendor claim at a stated precision** (INT4/INT8/FP4 are *not* comparable); only a handful of parts have independent third-party benchmarks, flagged inline. Recent shifts tracked here: **Hailo → Microchip** (acquisition closed Sep 21, 2026), **Groq** is now an inference cloud with its LPU IP licensed to NVIDIA (DOJ probe reported Sep 2026), **Blaize** under DOJ/SEC inquiry, **Ambarella** in reported NXP talks (no deal announced), **Axelera Europa** shipping (Sep 15, 2026). See the canonical [**Renames & Deprecations →**](https://github.com/Premchand006/awesome-embedded-ai-stack/blob/main/renames-and-deprecations.md).

## 📖 Table of Contents

- [🎯 What This Hub Solves](#-what-this-hub-solves)
- [🧩 What is Physical AI?](#-what-is-physical-ai)
- [🧭 The Two Market Vectors](#-the-two-market-vectors)
- [🧠 Architecture Philosophies](#-architecture-philosophies)
- [🏢 Company Landscape](#-company-landscape)
- [📊 Hardware Comparison](#-hardware-comparison)
- [🤖 VLA and World Models](#-vla-and-world-models)
- [🚀 Applications](#-applications)
- [📈 Future and Market](#-future-and-market)
- [🔁 Renames and Deprecations](#-renames-and-deprecations)
- [📚 Repository Structure](#-repository-structure)
- [🤝 Contributing](#-contributing)
- [📞 Support and Community](#-support-and-community)
- [🙏 Acknowledgements](#-acknowledgements)
- [⭐ Support This Project](#-support-this-project)
- [📝 How to Cite](#-how-to-cite)
- [📄 License](#-license)

> Welcome 👋 — if you're trying to make sense of who builds Physical-AI silicon, how their chips actually differ, and which models run on them, start with the [two market vectors](#-the-two-market-vectors) and the [company landscape](#-company-landscape).

---

## 🎯 What This Hub Solves

*The questions a buyer, builder, or analyst actually asks — answered with sources, not spin.*

The Physical-AI hardware space is loud with marketing TOPS numbers and near-identical "industry-leading" claims. This hub cuts through it:

### 1. "These chips all claim huge TOPS — how do they really differ?"
- They differ in **architecture philosophy**, not headline TOPS. → [Architecture Philosophies](architecture-philosophies/README.md)
- Side-by-side, precision-labeled specs. → [Hardware Comparison](hardware-comparison/README.md)

### 2. "Which company should I take seriously, and what's their actual edge?"
- Twenty-two **profiles** with history, software stack, status, and a strategic-edge read. → [Company Landscape](companies/README.md)
- A clear split between **edge specialists**, **embedded-SoC incumbents**, and **datacenter giants**. → [The Two Market Vectors](#-the-two-market-vectors)

### 3. "What's hype vs. real — and what just changed?"
- Every vendor figure is **labeled**; independent benchmarks are called out. → [Hardware Comparison](hardware-comparison/README.md)
- A living **renames/deprecations/status** page (Hailo→Microchip, Groq now a cloud, Coral reborn as open NPU IP). → [Renames & Deprecations](https://github.com/Premchand006/awesome-embedded-ai-stack/blob/main/renames-and-deprecations.md)

### 4. "What models actually run on this hardware?"
- The **VLA policies and world models** driving robots today. → [VLA and World Models](vla-and-world-models/README.md)

---

## 🧩 What is Physical AI?

*The 60-second version. Full treatment in [concepts](concepts/README.md).*

**Physical AI** is AI embedded in machines that **perceive, reason about, and act in the physical world** — robots, autonomous vehicles, drones, industrial automation. Unlike software-only AI, it **closes a loop with the environment** under real-time, safety-critical constraints, so the intelligence has to run **on the machine**.

Vendors frame building such a machine as a **"three-computer" workflow**:

```mermaid
flowchart LR
    TRAIN["1 - Train\nDGX / cloud GPUs"] --> SIM["2 - Simulate\nOmniverse + Cosmos\nsynthetic data"]
    SIM --> DEPLOY["3 - Deploy\nedge silicon on the robot"]
    DEPLOY -. "real-world data" .-> TRAIN
```

Train large models in the cloud → simulate and generate synthetic data with [world models](vla-and-world-models/README.md) → deploy the [VLA policy](vla-and-world-models/README.md) on [edge silicon](companies/README.md).

---

## 🧭 The Two Market Vectors

The landscape splits into two groups with different goals, power envelopes, and architectures:

```mermaid
flowchart LR

subgraph E["Edge AI Compute (Watts)"]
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

subgraph I["Embedded SoC Incumbents (robot-grade)"]
direction TB
NXP["NXP"]
TI["Texas Instruments"]
RE["Renesas"]
AMD["AMD"]
HR["Horizon / D-Robotics"]
RK["Rockchip"]
MT["MediaTek"]
end

P["Model Training & Optimization"]

subgraph D["Datacenter AI Compute (Kilowatts)"]
direction TB
NV["NVIDIA"]
GR["Groq"]
TT["Tenstorrent"]
end

E -->|"Edge Inference"| P
I -->|"Edge Inference"| P
P -->|"Training / Fine-Tuning"| D
D -.->|"Deploy Models"| E
D -.->|"Deploy Models"| I
```

- **On-Device Edge AI Specialists** — optimize performance-per-watt to run inference *inside* cameras, robots, cars, and PCs.
- **Embedded SoC Incumbents** — the processors robot OEMs design in for functional safety, long supply life, and real-time cores beside the NPU (NXP, TI, Renesas, AMD, Horizon/D-Robotics, Rockchip, MediaTek; plus Google Coral NPU, BrainChip and Black Sesame in the [company index](companies/README.md)).
- **Ultra-Scale Datacenter Giants** — train and serve the large models that edge devices ultimately run.

---

## 🧠 Architecture Philosophies

The real differentiator is **how each chip beats the "memory wall."** Full explainer: [architecture-philosophies](architecture-philosophies/README.md).

| Philosophy | Who | One-line idea |
|---|---|---|
| **Von Neumann / SIMT GPU** | NVIDIA | massively parallel threads + caches; total generality |
| **Heterogeneous NPU SoC** | Qualcomm, SiMa.ai, Ambarella, Intel, DeepX, NXP, TI, AMD, Horizon, Rockchip, MediaTek, Black Sesame | matrix engine beside CPU/ISP/real-time cores on one die |
| **Structural dataflow** | Hailo, MemryX, Blaize, NXP Ara | map layers to physical nodes; stream on-chip |
| **Reconfigurable dataflow** | Renesas (DRP-AI) | rewire the accelerator fabric per layer at run time |
| **Digital in-memory (D-IMC)** | Axelera | multiply-accumulate inside SRAM (digital) |
| **Analog in-memory** | EnCharge, Mythic | math in the analog domain; weights on-chip |
| **Event-based neuromorphic** | BrainChip (Akida) | compute only when input events change |
| **Deterministic LPU** | Groq | compiler schedules every op; no caches |
| **RISC-V tensor grid** | Tenstorrent | open, programmable RISC-V + matrix cores |
| **Open RISC-V NPU IP** | Google Coral NPU | royalty-free open NPU design for milliwatt devices |

---

## 🏢 Company Landscape

Deep profiles with verified specs and 2025–2026 news in [companies/](companies/README.md).

### On-Device Edge AI Specialists
| Brand | Software stack (CUDA equivalent) | Core architecture | Target environment | Strategic edge |
|---|---|---|---|---|
| [Hailo (Microchip)](companies/hailo.md) | Hailo AI Software Suite | Structural dataflow NPU | Smart cameras, automotive, retail | Best perf/watt for CV; mature ecosystem; Microchip-owned since Sep 2026 |
| [SiMa.ai](companies/sima-ai.md) | Palette + Edgematic (+ Palette Neat) | Heterogeneous MLSoC | Robotics, industrial, defense | Legacy C/C++ + AI on one SoC |
| [Axelera](companies/axelera.md) | Voyager SDK (TVM + GStreamer) | Digital in-memory (D-IMC) | Multi-stream vision, enterprise edge/DC | Cost-to-performance at many streams |
| [Qualcomm](companies/qualcomm.md) | Qualcomm AI Stack / AI Hub | Hexagon NPU | Mobile / PC / automotive / robotics / DC | Horizontal scale across devices; Dragonwing IQ10 for robots |
| [Blaize](companies/blaize.md) | AI Studio + Picasso | Graph Streaming Processor | Automotive, security, smart city | Programmable graph-native dataflow (under DOJ/SEC inquiry, 2026) |
| [DeepX](companies/deepx.md) | DXNN | Heterogeneous NPU | Robotics, IP cameras, AI PCs | TOPS/watt; "intelligent quantization" |
| [MemryX](companies/memryx.md) | MemryX SDK (open source) | At-memory dataflow | Developer / edge vision | Easiest to adopt; open SDK |
| [Mythic](companies/mythic.md) | Mythic ACE | Analog compute-in-memory | Edge vision, defense | Analog efficiency; weights on-chip |
| [EnCharge](companies/encharge.md) | EnCharge suite | Analog charge-domain IMC | AI PCs, laptops, workstations | ~20× perf/watt (claimed) |
| [Ambarella](companies/ambarella.md) | CVflow / Cooper | CVflow vision SoC | Security cameras, automotive, AMRs | Video + AI in one low-power SoC |
| [Intel](companies/intel.md) | OpenVINO (+ GenAI, NNCF) | Heterogeneous CPU + NPU + iGPU/dGPU | x86 edge servers, AI PCs, embedded | Zero new hardware; mature tooling; broad device coverage |

### Embedded SoC Incumbents (robot-grade)
All figures vendor-claimed; no independent hands-on benchmark existed for any of these as of Nov 2026. Full table with status in the [company index](companies/README.md#embedded-soc-incumbents-robot-grade).

| Brand | Software stack | Core architecture | Target environment | Flagship (vendor) |
|---|---|---|---|---|
| [NXP](companies/nxp.md) | eIQ (+ Ara SDK) | i.MX SoC + Ara discrete NPU (ex-Kinara) | Industrial, robotics, automotive | Ara240 (ex-Ara-2): 40 eTOPS (INT4/INT8/MSFP16), 6–10 W typ |
| [Texas Instruments](companies/texas-instruments.md) | Edge AI Studio / TIDL | C7x DSP + MMA | AMRs, ADAS, cameras | TDA4VM in Amazon Proteus; TDA54-Q1 up to 400 TOPS (precision not stated) |
| [Renesas](companies/renesas.md) | DRP-AI TVM | Reconfigurable DRP-AI3 | Cobots, AGVs, drones | RZ/V2H 8 dense / 80 sparse TOPS (INT8) |
| [AMD](companies/amd.md) | Ryzen AI Software / Vitis AI | x86 + XDNA 2 NPU + iGPU | Humanoids, industrial, automotive | Ryzen AI Embedded P100: 50 NPU TOPS (precision not stated) |
| [Horizon / D-Robotics](companies/horizon-robotics.md) | OpenExplorer + TogetherROS.Bot | Nash BPU + R52+ safety island | Humanoids, quadrupeds (China) | RDK S100P: 128 TOPS INT8-equivalent, $899 |
| [Rockchip](companies/rockchip.md) | RKNN-Toolkit2 / RKLLM | RKNPU SoC + stacked-DRAM co-processor | SBCs, low-cost robots | RK3588 6 TOPS INT8; RK1828 20 TOPS INT8 |
| [MediaTek](companies/mediatek.md) | NeuroPilot / Genio SDK | NPU in Arm SoC | Robots, drones, IIoT | Genio Pro >50 TOPS system-level (precision not stated) |
| [Google Coral NPU](companies/google-coral.md) | IREE / MLIR | Open RISC-V NPU IP | Wearables, ambient sensing | Synaptics SL2610 ≤1 TOPS |
| [BrainChip](companies/brainchip.md) | MetaTF | Event-based neuromorphic | Always-on sensing | AKD1500 ~0.8 TOPS, <300 mW |
| [Black Sesame](companies/black-sesame.md) | not public | NPU SoC / SesameX modules | Humanoids, service robots | Aura 70 TOPS (precision not stated) |

### Ultra-Scale Datacenter Giants
| Brand | Software stack | Core architecture | Target environment | Strategic edge |
|---|---|---|---|---|
| [NVIDIA](companies/nvidia.md) | CUDA + TensorRT / JetPack | SIMT GPU + Tensor Cores | Cloud + robotics edge | Full-stack moat; 2.2M+ developers |
| [Groq](companies/datacenter-context.md) | GroqCompiler | Deterministic LPU | Datacenter LLM inference | Inference cloud; LPU IP licensed to NVIDIA |
| [Tenstorrent](companies/datacenter-context.md) | TT-Metalium / TT-Buda | RISC-V Tensix grid | Datacenter training/inference | Open-source bare-metal kernels |

---

## 📊 Hardware Comparison

A taste of the flagship parts; full precision-labeled tables and caveats in [hardware-comparison/](hardware-comparison/README.md). Prefer an interactive short-list? Try the **[hardware &amp; runtime picker →](docs/picker/)** (budget · use case · power · ecosystem → ranked top-3). Both are generated from one source of truth: [`data/hardware.yaml`](data/hardware.yaml).

| Company | Flagship | AI perf (vendor) | Precision | Power | Memory |
|---|---|---|---|---|---|
| [NVIDIA](companies/nvidia.md) | Jetson AGX Thor | up to 2,070 TFLOPS | FP4 | 40–130 W | 128 GB |
| [NVIDIA](companies/nvidia.md) | Jetson T3000 (announced; Q1 2027) | 865 TFLOPS (sparse) | FP4 | not confirmed | 32 GB |
| [Hailo (Microchip)](companies/hailo.md) | Hailo-10H | 40 / 20 TOPS | INT4 / INT8 | ~2.5 W | 4–8 GB on-module |
| [Axelera](companies/axelera.md) | Europa (shipping Sep 2026) | 629 TOPS per AIPU | INT8 | 45 W TDP | 64 GB + 128 MB SRAM |
| [Qualcomm](companies/qualcomm.md) | Dragonwing IQ10 ref. design | 700 TOPS | not stated | not published | — |
| [Horizon / D-Robotics](companies/horizon-robotics.md) | RDK S100P | 128 TOPS | INT8-equivalent | board ≤150 W supply | 24 GB |
| [EnCharge](companies/encharge.md) | EN100 (M.2; early access) | 200+ TOPS | analog; precision not stated | 8.25 W | 32 GB |
| [SiMa.ai](companies/sima-ai.md) | Modalix | 50 TOPS | BF16 + INT8/16 | <10 W | on-chip |
| [Mythic](companies/mythic.md) | M1076 | 25 TOPS | analog | 3 W | 80M weights on-chip |
| [DeepX](companies/deepx.md) | DX-M1 | 25 TOPS | INT8 | 3–5 W | — |

> 🔬 Only **MemryX** (Phoronix), **Hailo-10H** and **Hailo-8** (CNX Software / widely third-party benchmarked), **Axelera Metis** (Hackster — ~270 FPS/W measured vs 614 claimed), **DeepX DX-M1** (Hackster), and **Groq** (~241 tok/s, Llama-2-70B) currently have genuinely independent third-party numbers. 🧾 The one audited edge result of 2026 is vendor-submitted: **Jetson AGX Thor** on the new **MLPerf Inference v6.1 Edge Agentic** benchmark (Sep 16, 2026) — 52.33 tok/s on Qwen3.6-27B, and 6.4× faster than a llama.cpp run on the same hardware ([NVIDIA Technical Blog](https://developer.nvidia.com/blog/tensorrt-edge-llm-completes-the-mlperf-edge-agentic-benchmark-6-4x-faster-on-jetson-agx-thor/)). Everything else is **vendor-claimed**.

---

## 🤖 VLA and World Models

The "brain" side of Physical AI — full coverage in [vla-and-world-models/](vla-and-world-models/README.md).

- **Vision-Language-Action (VLA) models** turn camera images + instructions into robot actions: **RT-2**, **OpenVLA** (7B, open), **π0 / π0.5** (Apache-2.0 via openpi; newer π0.6/π0.7 are closed and served via the Pi API), **SmolVLA** (450M), **NVIDIA Isaac GR00T N1.7** (Apr 2026, first GR00T licensed for commercial use), and closed frontier models **Gemini Robotics 2 / 2.5** and **Figure Helix 2.5**.
- **World foundation models** simulate reality and generate synthetic training data: **NVIDIA Cosmos 3** (Jun 1, 2026) merges the former Predict / Transfer / Reason families into one open omnimodel; Google's **Genie 4** is in research preview.
- **World-action models** — new in 2026 — predict future video and actions jointly: **NVIDIA GR00T 2** (Nov 2026), FastWAM, LingBot-VA.
- **[LeRobot](https://github.com/huggingface/lerobot)** (Hugging Face) is the open library that ties policies, datasets, and checkpoints together (v0.6.0, Jul 2026, added world-model policies).

---

## 🚀 Applications

Where it's deployed — full table in [applications/](applications/README.md).

| Vertical | What Physical AI does | Status (Nov 2026) and named anchor |
|---|---|---|
| Humanoid robots | manipulation, locomotion, VLA policies | **pilot** — Figure 03 at BMW Spartanburg (Jun 2026, no robot count disclosed) |
| AMRs / logistics | warehouse navigation, picking | **deployed at scale** — Amazon's 1M+ robots (Jul 2025) |
| Manufacturing | defect detection, predictive maintenance | **deployed at scale** — IFR: 5.08M industrial robots in operation (Sep 2026) |
| Automotive | perception, ADAS, robotaxis, autonomous trucking | **deployed at scale** — Waymo 500k+ paid rides/week (Q1 2026) |
| Drones | delivery, inspection, mapping | **deployed at scale** — Walmart 1M drone deliveries (May 2026) |
| Healthcare / surgical | surgical robotics, monitoring | **deployed at scale** — 12,094 da Vinci systems (Sep 2026) |
| Smart cities / security | video analytics, anomaly detection | steady *(not re-assessed in 2026)* |

---

## 📈 Future and Market

Why this is widely seen as the next frontier — with honest caveats — in [future-and-market/](future-and-market/README.md).

- The thesis: foundation models + simulation + edge compute matured at once, opening a path to general-purpose robots ("the ChatGPT moment for robotics," per NVIDIA's CES 2025 keynote).
- **Market size estimates diverge by 10×+** by definition — from ~$0.89B to ~$81B in 2025 across analysts. Use the **range**, cite scope + source + year — and anchor it to measured data: IFR counted **603,307** industrial robots installed in 2025 and **5.08M** in operation ([IFR, Sep 24, 2026](https://ifr.org/ifr-press-releases/five-million-robots-now-operate-in-factories-globally)).
- Robotics venture funding hit a record **$18.8B in H1 2026**, above the **$15B** of all 2025 ([Crunchbase News, Jun 22, 2026](https://news.crunchbase.com/robotics/startup-venture-funding-surges-2026-data/)), with money shifting toward robot-foundation-model companies. The largest confirmed rounds of 2026, from Prometheus ($12B) and Atoms ($1.7B) down to Rhoda AI ($450M), add up to about $29B. The sourced table is in [future-and-market](future-and-market/README.md#largest-physical-ai-rounds-of-2026-jan-1--dec-13).

---

## 🔁 Renames and Deprecations

What changed in 2024–2026 — don't act on stale info. The full page is maintained once, in the flagship repo: [canonical Renames & Deprecations →](https://github.com/Premchand006/awesome-embedded-ai-stack/blob/main/renames-and-deprecations.md).

| If a source says… | Today it's… | Source |
|---|---|---|
| "Hailo (independent)" | **Microchip's Hailo** (acquisition closed Sep 21, 2026) | [Nasdaq](https://www.nasdaq.com/articles/microchip-technology-completes-acquisition-hailo) |
| "Groq (independent)" / "NVIDIA Groq" | Groq Inc. is an **inference cloud**; LPU IP licensed and team hired by NVIDIA (Dec 2025; reported $17–20B; DOJ probe reported Sep 2026; framing contested) | [Bloomberg](https://www.bloomberg.com/news/articles/2026-11-06/neocloud-groq-aims-to-double-value-to-8-billion-amid-ai-selloff) |
| "Blaize, the startup" | **public company** (NASDAQ: BZAI), under DOJ/SEC inquiry since mid-2026 | [SEC 8-K](https://www.sec.gov/Archives/edgar/data/0001871638/000187163826000063/blz-20261005.htm) |
| "buy a Coral / Edge TPU" | legacy Edge TPU boards' status unclear; the Coral brand is now **Coral NPU**, open RISC-V NPU IP (Oct 2025). For a drop-in accelerator, Hailo (now Microchip) is the common substitute. | [Google Developers Blog](https://developers.googleblog.com/introducing-coral-npu-a-full-stack-platform-for-edge-ai/) |
| "Raspberry Pi AI Kit" | **AI HAT+ / AI HAT+ 2** (Hailo, now Microchip) | — |
| "TensorFlow Lite" | **LiteRT** | — |
| "AI Edge Torch" | **LiteRT Torch** | [GitHub](https://github.com/google-ai-edge/litert-torch) |
| "TensorRT Model Optimizer" | **NVIDIA Model Optimizer** (renamed Dec 8, 2025) | [GitHub](https://github.com/NVIDIA/Model-Optimizer) |
| "OpenVINO Model Optimizer" | **OVC** + `optimum-intel` | — |
| "Cosmos Predict 2.5 / Transfer 2.5 (latest)" | **Cosmos 3** (Jun 1, 2026) | [GitHub](https://github.com/nvidia-cosmos/cosmos-predict2.5) |
| "GR00T N1.5 in LeRobot" | **GR00T N1.7** (LeRobot v0.6.0) | [HF blog](https://huggingface.co/blog/lerobot-release-v060) |
| "ROS 2 Jazzy is the current LTS" | **Lyrical Luth** (released May 22, 2026; LTS to May 2031); Kilted reaches EOL Nov 2026 | [ROS Discourse](https://discourse.openrobotics.org/t/ros-2-lyrical-luth-released/55021) |
| "Foxglove Studio (open source)" | repo archived; use the **Foxglove SDK** | [GitHub](https://github.com/foxglove/foxglove-sdk) |
| "tinyML Foundation" | **EDGE AI Foundation** | [edgeaifoundation.org](https://www.edgeaifoundation.org) |

---

## 📚 Repository Structure

```text
awesome-physical-ai/
├── concepts/                  # what Physical AI is; the three-computer workflow
├── architecture-philosophies/ # 10 categories: SIMT, NPU SoC, dataflow, DRP, IMC, neuromorphic, LPU, RISC-V
├── companies/                 # 22 profiles + Groq/Tenstorrent context + master tables
├── hardware-comparison/       # side-by-side specs with status, vendor vs independent benchmarks
├── vla-and-world-models/      # VLAs with licenses, Cosmos 3, world-action models, LeRobot
├── applications/              # use cases by vertical with deployment status
├── future-and-market/         # why it's growing; sourced market ranges; milestones
└── awesome-resources/         # curated links (SDKs, papers, robot-learning, benchmarks)
```

> **Renames & deprecations** are maintained once, in the flagship repo:
> [awesome-embedded-ai-stack/renames-and-deprecations.md](https://github.com/Premchand006/awesome-embedded-ai-stack/blob/main/renames-and-deprecations.md).

### Explore by section
- 🧩 **[Concepts](concepts/README.md)** — the vocabulary and the three-computer workflow.
- 🧠 **[Architecture Philosophies](architecture-philosophies/README.md)** — how the chips really differ.
- 🏢 **[Companies](companies/README.md)** — 22 profiles + the master comparison.
- 📊 **[Hardware Comparison](hardware-comparison/README.md)** — precision-labeled spec tables.
- 🤖 **[VLA & World Models](vla-and-world-models/README.md)** — the models that drive robots.
- 🚀 **[Applications](applications/README.md)** — deployments by vertical.
- 📈 **[Future & Market](future-and-market/README.md)** — the growth thesis and the numbers.
- ⭐ **[Awesome Resources](awesome-resources/README.md)** — the curated link collection.

---

## 🤝 Contributing

This map is only as good as the community keeps it. **Great contributions:** correct a spec (with a dated primary source), add verified news, flag a status change, or add a high-signal resource. The quality bar is in **[CONTRIBUTING.md](CONTRIBUTING.md)**, and CI runs a link checker on every PR and `awesome-lint` (advisory) on the resource list.

**Quality standards:** cite a primary source with a date; label vendor claims; state precision for any TOPS figure; stay vendor-neutral.

Look for [`good first issue`](https://github.com/Premchand006/awesome-physical-ai/labels/good%20first%20issue) and [`help wanted`](https://github.com/Premchand006/awesome-physical-ai/labels/help%20wanted).

## 📞 Support and Community

- 🐛 **Issues** — correct a spec, flag a status change, or report a dead link (templates provided).
- 💡 **Pull requests** — propose a company, product, or resource; see [CONTRIBUTING.md](CONTRIBUTING.md).
- 🔁 **Spot something outdated?** — in a field this fast, fixing a stale number is the most valuable thing you can do.

---

## 🙏 Acknowledgements

Built in the spirit of the [Awesome](https://awesome.re) movement and the wider edge-AI and robotics communities. All product names and trademarks belong to their respective owners; this is an independent, vendor-neutral resource, and every figure is sourced or labeled as a vendor claim.

## ⭐ Support This Project

- ⭐ **Star** the repo so more builders and analysts find it.
- 🔗 **Share** it with someone comparing edge-AI silicon.
- 🤝 **Contribute** a corrected spec, a dated news item, or a new profile.

## 📝 How to Cite

If you reference this guide in a paper, report, or article, use GitHub's **"Cite this repository"** button (from [CITATION.cff](CITATION.cff)), or:

> Premchand006. *Physical AI Field Guide: a vendor-neutral guide to Physical-AI hardware, VLA models, and world models.* GitHub, 2026. <https://github.com/Premchand006/awesome-physical-ai>

## 📄 License

Prose/tables: **CC BY 4.0**. Code/snippets: **MIT**. See [LICENSE](LICENSE).

---

<div align="center">

**Mapping the machines that act in the real world — one sourced fact at a time.**
*Vendor-neutral • Precision-labeled • Community-curated*

</div>
