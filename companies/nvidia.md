# NVIDIA: CUDA + Jetson (SIMT GPU)

> NVIDIA describes Physical AI as a "three-computer" problem: train in the cloud (DGX), simulate and generate synthetic data (Omniverse + Cosmos), and deploy on the robot (Jetson). It sells the silicon and the software for every stage.

| | |
|---|---|
| Founded / HQ | 1993 · Santa Clara, CA |
| Architecture | Von Neumann / SIMT GPU + Tensor Cores |
| Edge flagship | Jetson AGX Thor (Jetson T5000 module); Thor-family T4000, and T3000/T2000 announced for Q1 2027 |
| Software stack | CUDA, JetPack 6/7 (7.2.1 current; adds T3000 support), TensorRT, DeepStream, Isaac ROS, Holoscan, Cosmos |
| Primary market | Cloud data centers and robotics/edge |
| Main advantage | One software stack from training to deployment (CUDA, 2.2M+ developers) |

## History
NVIDIA created the consumer GPU category in the 1990s, then turned the GPU into the substrate of modern AI with CUDA (2006). Its Jetson embedded line (2014 onward) brought that same stack to robots and cameras. By 2025 the company had turned to Physical AI and robotics as its next growth market; CEO Jensen Huang used his CES 2025 keynote (Jan 6, 2025) to argue that "the ChatGPT moment for general robotics is just around the corner." In 2026 it widened the Jetson ladder (T4000, T3000, T2000, Orin Nano 2) and shipped a new generation of open robot models (Cosmos 3, GR00T N1.7, GR00T 2; see [VLA and world models](../vla-and-world-models/README.md)).

## Architecture
Jetson uses the same SIMT (Single-Instruction, Multiple-Thread) GPU cores and Tensor Cores as NVIDIA's data-center parts, scaled down in power. Work is dispatched across thousands of threads, with data moving through cache hierarchies to the compute units. It is a highly refined Von Neumann design. The advantage is generality (any model, any precision) and the CUDA toolchain; the cost is higher power than fixed-function NPUs.

## Flagship products (verified)
All figures are vendor-claimed.

| Product | AI perf | Precision | Memory | Power | Price | Status |
|---|---|---|---|---|---|---|
| Jetson AGX Thor / T5000 | up to 2,070 TFLOPS (sparse) | FP4 | 128 GB LPDDR5X | 40-130 W | $5,499 dev kit; T5000 module $4,999 at 1k units ([NVIDIA Jetson FAQ](https://developer.nvidia.com/embedded/faq)) | shipping (GA Aug 2025) |
| Jetson T4000 (module) | ~1,200 TFLOPS | FP4 | 64 GB | 40-70 W ([NVIDIA blog](https://developer.nvidia.com/blog/accelerate-ai-inference-for-edge-and-robotics-with-nvidia-jetson-t4000-and-nvidia-jetpack-7-1/)) | $2,999 at 1k units ([NVIDIA Jetson FAQ](https://developer.nvidia.com/embedded/faq)) | available (Jan 2026) |
| Jetson T3000 (module) | 865 TFLOPS (sparse) | FP4 | 32 GB LPDDR5X, 273 GB/s | not confirmed (CNX: ~half of T5000) | not announced | announced Jul 15, 2026; ships Q1 2027 |
| Jetson T2000 (module) | 400 TFLOPS (sparse) | FP4 | 16 GB, 137 GB/s | not specified | not announced | announced Jul 15, 2026; ships Q1 2027 |
| Jetson Orin Nano Super | 67 TOPS | INT8 (sparse) | 8 GB | 7-25 W | $399 | shipping |
| Jetson Orin Nano 2 | 78 TOPS | precision not stated | 8 GB | ~9 W claimed for Super-level performance | not announced | announced Aug 25, 2026; H1 2027 |
| Jetson AGX Orin | up to 275 TOPS | INT8 (sparse) | 32/64 GB | 15-60 W | $3,499 dev kit; modules $1,799 (32 GB) and $2,999 (64 GB) at 1k units ([NVIDIA Jetson FAQ](https://developer.nvidia.com/embedded/faq)) | shipping |
| Jetson Orin NX (module) | 117 / 157 TOPS | INT8 (sparse) | 8 / 16 GB | 10-40 W | $649 / $999 at 1k units ([NVIDIA Jetson FAQ](https://developer.nvidia.com/embedded/faq)) | shipping |

Thor's T5000 pairs a Blackwell GPU (2,560 CUDA cores, 96 fifth-gen Tensor Cores) with a 14-core Arm Neoverse-V3AE CPU; NVIDIA cites 7.5× the AI compute and 3.5× the energy efficiency of AGX Orin.

The T3000 (1,536-core Blackwell GPU, 8-core Neoverse-V3AE, 25 GbE) and T2000 (1,024-core GPU, 6-core CPU, 10 GbE) are half-size (~50×87 mm) Thor-family modules; specs are preliminary, there is no dedicated dev kit, and NVIDIA claims T3000 matches T5000 on LLM/VLM inference (vendor claim) ([CNX Software, Jul 16, 2026](https://www.cnx-software.com/2026/07/16/nvidia-jetson-t2000-and-t3000-modules-for-edge-ai-and-robotics-applications/); [Connect Tech](https://connecttech.com/2026-07-jetson-t3000-announcement/)). For the Orin Nano 2, NVIDIA cites "78 TOPS" without a precision in any coverage found, and claims Super-level performance at ~40% less power ([HPCwire](https://www.hpcwire.com/off-the-wire/nvidia-unveils-jetson-orin-nano-2-for-robotics-and-edge-ai/); [Unite.AI](https://www.unite.ai/nvidia-unveils-jetson-orin-nano-2-to-redefine-entry-level-edge-ai/)). Some coverage says it "doubles" the Super's performance, which conflicts with 78 vs 67 TOPS. Treat both as unconfirmed until an official spec sheet appears.

## Software stack (here the "CUDA equivalent" is CUDA itself)
CUDA (parallel compute), TensorRT (inference optimization), DeepStream (GStreamer-based video analytics), Isaac ROS (GPU-accelerated ROS 2 via NITROS), Holoscan (low-latency sensor AI), and Cosmos world foundation models. JetPack 7.2.1 is current and adds T3000 support (per [CNX Software](https://www.cnx-software.com/2026/07/16/nvidia-jetson-t2000-and-t3000-modules-for-edge-ai-and-robotics-applications/)). Docs: [developer.nvidia.com/embedded/jetson-modules](https://developer.nvidia.com/embedded/jetson-modules) · [Jetson AI Lab](https://www.jetson-ai-lab.com/).

## News (2025-2026)
- Aug 2025: Jetson AGX Thor reached general availability at $3,499 (now $5,499); Boston Dynamics' all-electric Atlas runs Thor. *(NVIDIA Newsroom, Aug 2025.)*
- Dec 2025: NVIDIA struck a deal to license Groq's LPU architecture and acqui-hire its team, reported at $17B (Reuters/NYT) to $20B (other outlets) (see [datacenter-context.md](datacenter-context.md)). Framing is contested; after a U.S. Senate inquiry (~Mar 2026), a DOJ probe was reported on Sep 9, 2026 ([The Star/Reuters](https://www.thestar.com.my/tech/tech-news/2026/09/10/us-doj-probes-nvidia039s-licensing-deal-with-ai-startup-groq-nyt-reports)).
- Jan 2026 (CES): Jetson T4000 available at $1,999 (1k units) alongside new Physical-AI models. *([NVIDIA IR](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Releases-New-Physical-AI-Models-as-Global-Partners-Unveil-Next-Generation-Robots/default.aspx).)*
- Apr 2026: Isaac GR00T N1.7 (3B, Cosmos-Reason2-2B backbone), the first GR00T release with a commercial-use license. *([GitHub releases](https://github.com/NVIDIA/Isaac-GR00T/releases).)*
- Jun 1, 2026: Cosmos 3, a single open "omnimodel" for reasoning, world generation and action prediction, under OpenMDW 1.1. *([NVIDIA Newsroom](https://nvidianews.nvidia.com/news/nvidia-launches-cosmos-3-the-open-frontier-foundation-model-for-physical-ai).)*
- Jul 2026: NVIDIA raised prices across the Jetson line without an announcement. The AGX Thor dev kit went from $3,499 to $5,499, the T4000 module from $1,999 to $2,999 (1k units) and the Orin Nano Super kit from $249 to $399. *([CNX Software, Jul 22, 2026](https://www.cnx-software.com/2026/07/22/nvidia-increases-the-price-of-jetson-modules-and-devkits-by-up-to-101/).)*
- Jul 15, 2026: Jetson T3000 / T2000 announced for Q1 2027. *([CNX Software](https://www.cnx-software.com/2026/07/16/nvidia-jetson-t2000-and-t3000-modules-for-edge-ai-and-robotics-applications/).)*
- Aug 25, 2026: Jetson Orin Nano 2 announced for H1 2027. *([HPCwire](https://www.hpcwire.com/off-the-wire/nvidia-unveils-jetson-orin-nano-2-for-robotics-and-edge-ai/).)*
- Sep 16, 2026: Jetson AGX Thor posted the first MLPerf Inference v6.1 Edge Agentic result (audited, vendor-submitted): 52.33 output tok/s, 247 ms median TTFT, 87.94% BFCL accuracy on Qwen3.6-27B (NVFP4) with TensorRT Edge-LLM. The workload finished 6.4× faster than a llama.cpp reference run on the same hardware. *([NVIDIA Technical Blog](https://developer.nvidia.com/blog/tensorrt-edge-llm-completes-the-mlperf-edge-agentic-benchmark-6-4x-faster-on-jetson-agx-thor/).)*
- Nov 2026: GR00T 2 world-action model announced (code "available in December"; weights and license not yet announced). *([GR00T 2 project page](https://research.nvidia.com/labs/gear/gr00t-2).)*

Caveat: Thor's 2,070 TFLOPS and the T3000/T2000 figures are FP4 sparse; they are not comparable to INT8 TOPS quoted by edge NPUs. The MLPerf v6.1 result is audited but NVIDIA-submitted, and it mainly shows how much the software stack matters on fixed hardware.
