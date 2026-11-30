# Rockchip — RKNN-Toolkit2 / RKLLM (RKNPU)

> The low-cost baseline. Rockchip's **RK3588** is the NPU inside a huge range of single-board computers and hobby robots, and its **RK1820/RK1828** co-processors bolt stacked DRAM onto an NPU to run small LLMs and VLMs.

| | |
|---|---|
| **Founded / HQ** | 2001 · Fuzhou, China |
| **Architecture** | Heterogeneous **RKNPU SoC**; RK182x is an NPU co-processor with **3D-stacked DRAM** |
| **Edge flagship** | RK3588 (SoC); RK1828 (LLM/VLM co-processor) |
| **Software stack** | **RKNN-Toolkit2** (vision) / **RKLLM** (LLMs) |
| **Primary market** | SBCs, low-cost robots, AIoT |
| **Strategic edge** | Cheapest NPU ecosystem with a very large SBC install base |

## History
The RK3588's 6 TOPS NPU became the de-facto low-cost robotics and SBC baseline. Rockchip followed with the **RK3668** (Jul 2025; 10-core Cortex-A730/A530, 16 TOPS RKNN-P3 NPU) and the **RK1820/RK1828** LLM/VLM co-processors, with dev kits reviewed in Dec 2025 ([CNX Software, Jul 18, 2025](https://www.cnx-software.com/2025/07/18/rockchip-unveils-rk3668-10-core-arm-cortex-a730-cortex-a530-soc-with-16-tops-npu-rk182x-llm-vlm-co-processor/); [CNX Software, Dec 30, 2025](https://www.cnx-software.com/2025/12/30/rockchip-rk1820-rk1828-so-dimm-and-m-2-llm-vlm-ai-accelerator-modules-devkits-and-benchmarks/)).

## Architecture
The RK182x parts pair a 20 TOPS NPU and a multi-core RISC-V CPU with **2.5 GB (RK1820) or 5 GB (RK1828) of 3D-stacked DRAM**, so a ≤3B or ≤7B-parameter model fits next to the compute. They attach to an RK3588 host via SO-DIMM (Jetson Nano/NX carrier-compatible) or M.2.

## Flagship products (vendor-claimed)
| Product | AI perf | Precision | Memory | Power | Price | Status |
|---|---|---|---|---|---|---|
| **RK3588** | 6 TOPS | INT8 | system | SoC-level | — | available |
| **RK3668** | 16 TOPS | precision not stated in source | system | — | — | announced Jul 2025 |
| **RK1820** | 20 TOPS | INT8 | 2.5 GB stacked DRAM | not published (heatsink required) | Firefly dev kit $889 incl. RK3588 SoM | B2B |
| **RK1828** | 20 TOPS | INT8 | 5 GB stacked DRAM | not published (heatsink required) | Firefly dev kit $1,029 incl. RK3588 SoM | B2B |

The **RK3688** NPU figure conflicts across sources (16 TOPS at its Oct 2024 tease vs 32 TOPS in later coverage) and its launch status is unresolved ([CNX Software, Oct 4, 2024](https://www.cnx-software.com/2024/10/04/rockchip-rk3688-armv9-3-aiot-processor-to-feature-a-16-tops-npu-ufs-4-0-storage/)).

## Software stack
**RKNN-Toolkit2** converts vision models for the RKNPU; **RKLLM** handles LLM/VLM deployment ([CNX Software](https://www.cnx-software.com/2025/12/30/rockchip-rk1820-rk1828-so-dimm-and-m-2-llm-vlm-ai-accelerator-modules-devkits-and-benchmarks/)).

## Benchmarks (partner and third-party)
- **Partner (Radxa) tests:** **no benefit of RK1828 over the RK3588's own 6 TOPS NPU** on CNN vision (YOLOv5s, ResNet50).
- **Vendor:** Rockchip claims 59–180 tok/s on 3B/7B LLMs/VLMs on RK182x.
- **Third-party:** CNX's own 2024 RK3588 baseline is ≈14 tok/s on Qwen2-1.8B (W8A8) — a different quantization, so not directly comparable.

Source for all three: [CNX Software, Dec 30, 2025](https://www.cnx-software.com/2025/12/30/rockchip-rk1820-rk1828-so-dimm-and-m-2-llm-vlm-ai-accelerator-modules-devkits-and-benchmarks/).

**Caveat:** the RK182x co-processors help LLM/VLM workloads, not classic CNN vision; their power draw is unpublished.
