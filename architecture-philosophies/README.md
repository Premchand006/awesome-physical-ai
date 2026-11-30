# Architecture Philosophies

Every AI chip is an answer to one question: **how do you move the math and the data so the network runs fast without burning energy shuffling bytes?** The "memory wall" — the cost of moving data between memory and compute — dominates AI energy use, and each philosophy attacks it differently. Understanding these ten approaches explains why the [companies](../companies/README.md) look so different. (Categories 8–10 were added in the 2026-11-30 review alongside the new [embedded-SoC incumbent profiles](../companies/README.md#embedded-soc-incumbents-robot-grade).)

## 1. Von Neumann / SIMT GPU
**Who:** NVIDIA (Jetson). **How:** thousands of threads (Single-Instruction, Multiple-Thread) execute in lockstep, with data passing through multi-level caches to Tensor Cores. **Strength:** total generality — any model, any precision, the richest toolchain (CUDA). **Cost:** the constant data movement through the cache hierarchy is power-hungry relative to fixed-function designs.

## 2. Heterogeneous NPU SoC
**Who:** Qualcomm (Hexagon), SiMa.ai (MLSoC), Ambarella (CVflow), Intel (Core Ultra NPU via [OpenVINO](../companies/intel.md)), DeepX, [NXP](../companies/nxp.md) (i.MX + eIQ Neutron NPU), [Horizon / D-Robotics](../companies/horizon-robotics.md) (Nash BPU), [Rockchip](../companies/rockchip.md) (RKNPU), [MediaTek](../companies/mediatek.md) (Genio), [Black Sesame](../companies/black-sesame.md). **How:** a fixed-function matrix/tensor engine sits beside CPU cores, real-time/safety cores and (often) an image-signal processor on one die, so vision + control + AI run together. **Strength:** whole-application efficiency; great for real systems that aren't pure deep learning. **Cost:** less flexible than a GPU for arbitrary research models.

*Two variants are filed here with a note:* [Texas Instruments](../companies/texas-instruments.md) uses a **C7x DSP plus matrix-multiply accelerator** ("C7 NPU") rather than a dedicated NPU, and [AMD](../companies/amd.md)'s **XDNA 2** NPU is a spatial array of AI Engine tiles inherited from Xilinx — internally closer to dataflow, but sold as one block of an x86 SoC.

## 3. Structural dataflow
**Who:** Hailo, MemryX, Blaize (GSP), NXP Ara (ex-Kinara discrete NPU). **How:** the network's layers are **mapped directly onto physical compute/memory nodes**; activations stream layer-to-layer on-chip like an assembly line, so weights and intermediates rarely touch external DRAM. **Strength:** excellent performance-per-watt for CV. **Cost:** custom models must be compiled/quantized to fit the fabric.

## 4. Digital in-memory computing (D-IMC)
**Who:** Axelera (Metis/Europa). **How:** multiply-accumulate happens **inside the SRAM array**, in the digital domain — bypassing the memory wall while avoiding analog noise. **Strength:** high throughput-per-watt and per-dollar for dense vision. **Cost:** newer toolchains; on-chip SRAM caps model size.

## 5. Analog in-memory computing
**Who:** EnCharge (charge-domain), Mythic (embedded flash). **How:** the math is performed in the **analog domain** within memory cells — summing charge or current — with all weights stored on-chip. **Strength:** potentially the best energy efficiency of all (Mythic claims ~120 TOPS/W for a next-gen part; EnCharge ~20× perf/watt). **Cost:** analog precision/calibration is the historical challenge; EnCharge's charge-domain approach specifically targets that. *(Both companies' headline numbers are vendor claims pending independent benchmarks.)*

## 6. Deterministic LPU
**Who:** Groq (LPU IP now licensed to NVIDIA; Groq itself operates an inference cloud). **How:** **no caches, no branch predictors, no out-of-order execution** — the compiler schedules every operation and data movement ahead of time, so latency is perfectly predictable. **Strength:** lowest-latency large-model inference. **Cost:** tiny on-chip SRAM means a big model is sharded across many chained cards.

## 7. RISC-V tensor grid
**Who:** Tenstorrent (Tensix). **How:** a grid of cores combining **RISC-V** with matrix/vector engines, programmable down to **open-source bare-metal kernels**. **Strength:** openness and flexibility. **Cost:** the developer owns more of the low-level optimization.

## 8. Reconfigurable dataflow
**Who:** [Renesas](../companies/renesas.md) (DRP-AI on RZ/V2H, RZ/V2N). **How:** a **dynamically reconfigurable processor** rewires its compute fabric per layer at run time instead of using a fixed systolic array; Renesas pairs it with real-time Cortex-R/M cores for robot control ([CNX Software, Mar 4, 2024](https://www.cnx-software.com/2024/03/04/renesas-rz-v2h-cortex-a55-r8-m33-mpu-80-tops-ai-accelerator-robotics-autonomous-applications/)). **Strength:** low power with vision + control on one MPU. **Cost:** headline TOPS depend on pruning/sparsity (8 dense vs 80 sparse TOPS on RZ/V2H), and the toolchain is vendor-specific.

## 9. Event-based neuromorphic
**Who:** [BrainChip](../companies/brainchip.md) (Akida AKD1500). **How:** computation is triggered by **sparse input events** rather than dense frames, so power scales with activity ([CNX Software, Sep 21, 2026](https://www.cnx-software.com/2026/09/21/brainchip-akd1500-m-2-and-pcie-edge-ai-cards-brainboard-1500-spi-module/)). **Strength:** sub-300 mW always-on sensing. **Cost:** sub-1 TOPS throughput and a narrow model set; GOPS are not comparable to dense INT8 TOPS.

## 10. Open RISC-V NPU IP
**Who:** [Google Coral NPU](../companies/google-coral.md) (first silicon: Synaptics Astra SL2610). **How:** an **Apache-2.0 open NPU design** — scalar core + RISC-V vector unit + quantized MAC engine — that chipmakers license royalty-free and compile to with MLIR/IREE ([Google Developers Blog](https://developers.googleblog.com/introducing-coral-npu-a-full-stack-platform-for-edge-ai/)). **Strength:** openness, standard compiler flow, no license fees. **Cost:** milliwatt-class (≤1 TOPS on first silicon), so it serves wearables and sensors, not robot brains.

## Quick map
| Philosophy | Beats the memory wall by… | Trade-off |
|---|---|---|
| SIMT GPU | brute-force parallelism + caches | power |
| Heterogeneous NPU | co-locating CV/AI/control | flexibility |
| Structural dataflow | keeping activations on-chip | model fit/compile |
| Digital IMC | computing inside SRAM (digital) | model size, tooling maturity |
| Analog IMC | computing inside memory (analog) | precision/calibration |
| Deterministic LPU | compile-time scheduling | SRAM capacity → card chaining |
| RISC-V grid | open programmable cores | low-level effort |
| Reconfigurable dataflow | reshaping the fabric per layer | sparsity-dependent TOPS; vendor toolchain |
| Event-based neuromorphic | computing only on change | throughput, model coverage |
| Open RISC-V NPU IP | royalty-free, standard compiler | milliwatt-class performance |

➡️ See these philosophies embodied in the [company profiles](../companies/README.md).
