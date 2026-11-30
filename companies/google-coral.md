# Google Coral NPU — open RISC-V NPU IP (+ Synaptics silicon)

> The Coral brand reborn as **open hardware IP**. Coral NPU is an Apache-2.0 RISC-V neural-processing design for milliwatt-class "always-on" devices — wearables, hearables and ambient sensors — with first silicon from Synaptics.

| | |
|---|---|
| **Founded / HQ** | Google (Mountain View, CA); Coral NPU announced Oct 2025 |
| **Architecture** | **Open RISC-V vector + matrix NPU IP**: scalar core + RISC-V vector unit + quantized MAC engine |
| **Edge flagship** | Coral NPU IP; first silicon in **Synaptics Astra SL2610** |
| **Software stack** | **IREE / MLIR** compiler (ingests PyTorch, JAX/StableHLO, LiteRT/TOSA) |
| **Primary market** | Wearables, hearables, AR glasses, ambient IoT |
| **Strategic edge** | Royalty-free open NPU IP (Apache 2.0) with a standard compiler flow |

## History
Google's original **Coral Edge TPU** (4 TOPS INT8 at ~1 W, vendor) was a popular hobbyist accelerator. In **Oct 2025** Google released **Coral NPU**, an open-source, Apache-2.0 RISC-V NPU IP with a full compiler stack ([Google Developers Blog](https://developers.googleblog.com/introducing-coral-npu-a-full-stack-platform-for-edge-ai/); [CNX Software, Oct 17, 2025](https://www.cnx-software.com/2025/10/17/google-open-source-coral-npu-synaptics-sl2610-edge-ai-socs/)). **The status of the legacy Edge TPU boards (USB Accelerator, M.2, Dev Board) is not stated** in Google's product brief and was not found elsewhere.

## Architecture
Coral NPU combines a scalar core, a RISC-V vector unit and a quantized MAC engine (**256 MACs/cycle**, 8-bit multiplies into 32-bit accumulators). It supports **int8 / int16 / FP16 / BF16 / FP32**, with ISA `rv32imf_zve32x` plus matrix extensions ([Coral product brief](https://developers.google.com/coral/guides/product-brief)). This guide lists it as a separate **open RISC-V NPU IP** category.

## Flagship products (vendor-claimed)
| Product | AI perf | Precision | Power | Status |
|---|---|---|---|---|
| **Synaptics Astra SL2610** ("Torq" NPU subsystem) | up to 1 TOPS | int8/int16, FP16/BF16 supported | milliwatt-class | sampling Oct 2025; GA planned Q2 2026 (not confirmed) |
| **Legacy Edge TPU** | 4 TOPS | INT8 | ~1 W | status unclear |

## Software stack
The compiler is built on **MLIR/IREE** and ingests PyTorch, JAX (StableHLO) and LiteRT (TOSA) models ([Coral product brief](https://developers.google.com/coral/guides/product-brief)).

## Latest news (2025–2026)
- **Oct 2025:** **Coral NPU** released as open-source IP; Synaptics SL2610 announced as first silicon. *([Google Developers Blog](https://developers.googleblog.com/introducing-coral-npu-a-full-stack-platform-for-edge-ai/).)*

**Caveat:** Coral NPU is **not robot-brain silicon** — it fills the always-on sensing tier. "Buy a Coral" advice from 2019–2023 refers to the legacy Edge TPU, whose 2026 status is unclear. No independent benchmark was found as of Nov 2026.
