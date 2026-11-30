# Intel — OpenVINO (heterogeneous CPU / NPU / GPU)

> The "use the silicon you already own" play. OpenVINO runs accelerated inference across Intel **CPU, integrated GPU, NPU (Core Ultra), and Arc** GPUs, and is increasingly capable for on-device generative AI.

| | |
|---|---|
| **Founded / HQ** | 1968 · Santa Clara, CA |
| **Architecture** | Heterogeneous CPU + NPU + iGPU/dGPU |
| **Edge flagship** | Core Ultra (NPU), incl. **Panther Lake / Core Ultra Series 3** (Jan 2026) + Arc / Arc Pro GPUs |
| **Software stack** | OpenVINO (+ OpenVINO GenAI, NNCF, OVC); Robotics AI Suite |
| **Primary market** | x86 edge servers, AI PCs, embedded |
| **Strategic edge** | Zero new hardware; mature tooling and notebooks; broad device coverage |

## History
Intel entered edge AI through software (OpenVINO, first released 2018) and a string of acquisitions (Movidius VPUs, Habana/Gaudi for the data center). With **Core Ultra** (2024→) it brought a dedicated **NPU** to mainstream x86, making "AI PC" inference a first-class OpenVINO target. **Panther Lake** (Core Ultra Series 3, Jan 2026, Intel 18A) raised the NPU to a fifth generation.

## Architecture
OpenVINO abstracts a **heterogeneous** target: the same model can run on CPU (via the oneDNN/MLAS-style kernels), the iGPU, the NPU, or an Arc GPU, with an `AUTO` device that distributes work. This is a Von Neumann substrate, but the NPU adds a fixed-function matrix engine for efficiency.

## Flagship products (verified)
| Product | Role | Notes |
|---|---|---|
| **Core Ultra (NPU)** | on-device AI PC inference | INT8/FP16; `torch.compile` NPU path |
| **Panther Lake / Core Ultra Series 3** (Jan 2026, Intel 18A) | AI PC / edge | NPU 5 up to **50 TOPS INT8** (some reviewers cite 48); Arc B390 iGPU up to 122 TOPS; platform ~172–180 TOPS — all vendor figures, GPU/platform precision not stated ([TechPowerUp](https://www.techpowerup.com/review/intel-panther-lake-technical-deep-dive/10.html)) |
| **Arc / Arc Pro GPUs** | edge inference / workstation | incl. Arc Pro B-series |
| **Gaudi** | data-center training/inference | separate from the edge line |

Panther Lake edge/IoT SKUs and dates were not confirmed in the 2026-11-30 review.

## Software stack (the "CUDA equivalent" for Intel)
**OpenVINO 2026.4** is current: 2026.2 deprecated `start_chat()`/`finish_chat()` in favor of passing a ChatHistory to `generate()`, and 2026.4 adds NPU ITT profiling and fixes Qwen3 contexts above 8K on the NPU ([OpenVINO release notes](https://docs.openvino.ai/releasenotes); [GitHub releases](https://github.com/openvinotoolkit/openvino/releases)). **OpenVINO GenAI** is the LLM/VLM path; **NNCF** handles INT8/INT4 compression; **OVC** converts models. The **Robotics AI Suite 2026.2** packages robotics pipelines on Intel hardware ([Intel Open Edge docs](https://docs.openedgeplatform.intel.com/dev/edge-ai-suites/robotics-ai-suite/resources/release-notes.html)). Repo: [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) · notebooks: [openvino_notebooks](https://github.com/openvinotoolkit/openvino_notebooks).

> ⚠️ **Deprecations (flag these):** the legacy **Model Optimizer** and the **`openvino-dev`** package are removed; NNCF `create_compressed_model()` is deprecated → use `nncf.quantize()`. The **Open Model Zoo** is removed from the OpenVINO docs and distribution (the docs model-zoo page returned 404 on 2026-11-30), but its [GitHub repo](https://github.com/openvinotoolkit/open_model_zoo) is not archived and was still being updated (last push 2026-11-27, checked via the GitHub API). For pre-converted LLMs, the OpenVINO Hugging Face organization is the newer home. See the canonical [renames-and-deprecations.md](https://github.com/Premchand006/awesome-embedded-ai-stack/blob/main/renames-and-deprecations.md).

## Latest news (2025–2026)
- **2025:** OpenVINO 2025.x added a GGUF reader (run llama.cpp models), Mixture-of-Experts support (Qwen3-30B, GPT-OSS-20B), NPU `torch.compile`, and Windows ML gold support.
- **Jan 2026:** **Panther Lake / Core Ultra Series 3** launched on Intel 18A with NPU 5 (up to 50 INT8 TOPS, vendor). *([TechPowerUp](https://www.techpowerup.com/review/intel-panther-lake-technical-deep-dive/10.html).)*
- **2026:** OpenVINO moved through 2026.0 → 2026.4; Robotics AI Suite 2026.2 released. *([OpenVINO release notes](https://docs.openvino.ai/releasenotes); [Intel Open Edge docs](https://docs.openedgeplatform.intel.com/dev/edge-ai-suites/robotics-ai-suite/resources/release-notes.html).)*
- **Nov 12, 2026:** Intel Korea signed an MOU with [DeepX](deepx.md) to integrate DeepX's NPU into OpenVINO (model conversion, runtime compatibility, an x86-host robotics demo). *([BigGo Finance](https://finance.biggo.com/news/cf11447e-b8d0-4c0a-810d-c179b0f7bbc9).)*
- Ongoing strategy debate around Intel's foundry and AI-accelerator roadmap (Gaudi vs the broader market).

**Caveat:** OpenVINO's strength is breadth and zero added hardware cost; for the heaviest workloads a dedicated GPU/NPU card still wins on raw throughput. Panther Lake TOPS figures are vendor platform numbers.
