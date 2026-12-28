# Architecture philosophies

Every AI chip answers one question: how do you move the math and the data so the network runs fast without wasting energy shuffling bytes? The "memory wall", the cost of moving data between memory and compute, accounts for most of the energy in AI workloads, and each design below attacks it a different way. These ten approaches explain why the [companies](../companies/README.md) look so different. Categories 8 to 10 were added in the 2026-11-30 review along with the [embedded-SoC incumbent profiles](../companies/README.md#embedded-soc-incumbents-robot-grade).

## 1. Von Neumann / SIMT GPU
Used by NVIDIA (Jetson). Thousands of threads (Single-Instruction, Multiple-Thread) run in lockstep, and data passes through multi-level caches to the Tensor Cores. The GPU runs any model at any precision and has the most mature toolchain (CUDA). The price is power: moving data through the cache hierarchy costs more energy than in fixed-function designs.

## 2. Heterogeneous NPU SoC
Used by Qualcomm (Hexagon), SiMa.ai (MLSoC), Ambarella (CVflow), Intel (Core Ultra NPU via [OpenVINO](../companies/intel.md)), DeepX, [NXP](../companies/nxp.md) (i.MX with the eIQ Neutron NPU), [Horizon / D-Robotics](../companies/horizon-robotics.md) (Nash BPU), [Rockchip](../companies/rockchip.md) (RKNPU), [MediaTek](../companies/mediatek.md) (Genio) and [Black Sesame](../companies/black-sesame.md). A fixed-function matrix engine sits on one die with CPU cores, real-time or safety cores and often an image signal processor, so vision, control and AI run together. That makes the whole application efficient, which suits real systems that are not pure deep learning. It is less flexible than a GPU for arbitrary research models.

Two variants are filed here with a note. [Texas Instruments](../companies/texas-instruments.md) uses a C7x DSP plus a matrix-multiply accelerator (the "C7 NPU") instead of a dedicated NPU. [AMD](../companies/amd.md)'s XDNA 2 NPU is a spatial array of AI Engine tiles inherited from Xilinx; internally it is closer to dataflow, but it ships as one block of an x86 SoC.

## 3. Structural dataflow
Used by Hailo, MemryX, Blaize (GSP) and NXP Ara (the former Kinara discrete NPU). The network's layers are mapped onto physical compute and memory nodes, and activations stream from layer to layer on-chip like an assembly line, so weights and intermediate results rarely touch external DRAM. Performance per watt on vision models is very good. Custom models have to be compiled and quantized to fit the fabric.

## 4. Digital in-memory computing (D-IMC)
Used by Axelera (Metis, Europa). Multiply-accumulate happens inside the SRAM array in the digital domain, which gets around the memory wall without the noise problems of analog designs. Throughput per watt and per dollar is high for dense vision. The toolchains are newer, and on-chip SRAM limits model size.

## 5. Analog in-memory computing
Used by EnCharge (charge-domain) and Mythic (embedded flash). The math happens in the analog domain inside the memory cells, by summing charge or current. Mythic keeps all weights on-chip in flash. EnCharge computes in on-chip RAM and adds LPDDR on the card, 32 GB on the EN100 M.2 ([EN100 product page](https://en100.enchargeai.com)), so larger models do not have to fit on the chip. This could give the best energy efficiency of any approach: Mythic claims ~120 TOPS/W for a next-generation part, and EnCharge claims ~20× the performance per watt of digital accelerators. Analog precision and calibration have always been the hard part, and EnCharge's charge-domain design targets exactly that. Both companies' headline numbers are vendor claims with no independent benchmark yet.

## 6. Deterministic LPU
Used by Groq, whose LPU IP is now licensed to NVIDIA; Groq itself runs an inference cloud. The chip has no caches, no branch predictors and no out-of-order execution. The compiler schedules every operation and data movement ahead of time, so latency is fully predictable, and large-model inference latency is the lowest in this list. On-chip SRAM is small, so a big model is split across many chained cards.

## 7. RISC-V tensor grid
Used by Tenstorrent (Tensix). A grid of cores combines RISC-V with matrix and vector engines and can be programmed down to open-source bare-metal kernels. It is open and flexible, but the developer does more of the low-level optimization.

## 8. Reconfigurable dataflow
Used by [Renesas](../companies/renesas.md) (DRP-AI on RZ/V2H and RZ/V2N). A dynamically reconfigurable processor rewires its compute fabric for each layer at run time instead of using a fixed systolic array. Renesas pairs it with real-time Cortex-R and Cortex-M cores for robot control ([CNX Software, Mar 4, 2024](https://www.cnx-software.com/2024/03/04/renesas-rz-v2h-cortex-a55-r8-m33-mpu-80-tops-ai-accelerator-robotics-autonomous-applications/)). Vision and control run on one low-power MPU. The headline TOPS depend on pruning and sparsity (8 dense vs 80 sparse TOPS on RZ/V2H), and the toolchain is vendor-specific.

## 9. Event-based neuromorphic
Used by [BrainChip](../companies/brainchip.md) (Akida AKD1500). Computation is triggered by sparse input events instead of dense frames, so power scales with activity ([CNX Software, Sep 21, 2026](https://www.cnx-software.com/2026/09/21/brainchip-akd1500-m-2-and-pcie-edge-ai-cards-brainboard-1500-spi-module/)). That allows always-on sensing under 300 mW. Throughput is below 1 TOPS, the supported model set is narrow, and its GOPS figures are not comparable to dense INT8 TOPS.

## 10. Open RISC-V NPU IP
Used by [Google Coral NPU](../companies/google-coral.md), with Synaptics Astra SL2610 as the first silicon. It is an Apache-2.0 open NPU design (a scalar core, a RISC-V vector unit and a quantized MAC engine) that chipmakers can license royalty-free and target with MLIR/IREE ([Google Developers Blog](https://developers.googleblog.com/introducing-coral-npu-a-full-stack-platform-for-edge-ai/)). The design is open, uses a standard compiler flow and has no license fees. It is milliwatt-class (≤1 TOPS on first silicon), so it suits wearables and sensors, not robot brains.

## Quick map
| Philosophy | How it gets around the memory wall | Trade-off |
|---|---|---|
| SIMT GPU | massive parallelism plus caches | power |
| Heterogeneous NPU | vision, AI and control on one die | flexibility |
| Structural dataflow | activations stay on-chip | models must be compiled to fit |
| Digital IMC | compute inside SRAM (digital) | model size, young tooling |
| Analog IMC | compute inside memory (analog) | precision and calibration |
| Deterministic LPU | compile-time scheduling | small SRAM, so cards are chained |
| RISC-V grid | open programmable cores | low-level effort |
| Reconfigurable dataflow | fabric reshaped per layer | sparsity-dependent TOPS; vendor toolchain |
| Event-based neuromorphic | compute only when input changes | throughput, model coverage |
| Open RISC-V NPU IP | royalty-free design, standard compiler | milliwatt-class performance |

The [company profiles](../companies/README.md) show each design in real products.
