# SiMa.ai: Palette (software-centric heterogeneous MLSoC)

> SiMa.ai calls itself a "software-first" edge-AI company. Its pitch is that you can port existing C/C++ code and run it next to an AI network on one SoC, using a one-click toolchain, which suits mixed robotics and industrial pipelines.

| | |
|---|---|
| Founded / HQ | 2018 · San Jose, CA (Krishna Rangasayee) |
| Architecture | Heterogeneous MLSoC (MLA + Arm + ISP on one chip) |
| Edge flagship | MLSoC Modalix (M50 / M100 / M200), in production on TSMC 6 nm |
| Software stack | Palette SDK + Edgematic (no-code) on "SiMa.ai ONE"; Palette Neat agentic dev environment (2026) |
| Primary market | Robotics, industrial automation, aerospace/defense, smart vision, healthcare |
| Main advantage | Whole-application acceleration; legacy code + AI network on one SoC |

## History
Founded in 2018, SiMa.ai shipped its first 50-TOPS MLSoC for computer vision, then expanded to multimodal generative AI with Modalix. It has raised ~$500M total: an $85M round led by Maverick Capital with StepStone (dated Aug 1, 2025 in the original profile; other coverage dates it July 2025) and a $150M Series C at a $1.45B valuation on Sep 28, 2026, co-led by Fidelity and Amplify ([SiliconANGLE](https://siliconangle.com/2026/09/28/physical-ai-custom-chip-producer-sima-ai-raises-150m-at-1-45b-valuation/); [Forbes](https://www.forbes.com/sites/johnkoetsier/2026/09/28/ai-eating-the-world-simaai-is-selling-teeth--and-raised-150-million-to-sharpen-them/)).

## Architecture
The MLSoC integrates a Machine Learning Accelerator (MLA), Arm application cores, and an image-signal processor on one die. The selling point is *heterogeneous* execution: classical CV and control code (C/C++) runs next to the neural network without leaving the chip, which suits pipelines that aren't pure deep learning.

## Flagship products (verified)
| Product | AI perf | Precision | Power | Notes |
|---|---|---|---|---|
| MLSoC (Gen 1) | 50 TOPS | INT8 | low | vision focus |
| Modalix M50/M100/M200 | 50 TOPS (M50) | BF16 + INT8/INT16 | <10 W | multimodal/GenAI; in production (TSMC 6 nm) |
| Next-gen Modalix (roadmap) | 1,000 TOPS target | precision not stated | n/a | vendor roadmap; new hardware H1 2028 |

A system-on-module (with Enclustra) was announced March 10, 2025. At launch in Aug 2025 the Modalix module cost $349 (8 GB) or $599 (32 GB) at 1k units, and the DevKit $1,499 ([SiMa.ai](https://sima.ai/press-release/sima-ai-next-gen-platform-for-physical-ai-in-production)). No later price change was found. SiMa claims "2× the performance at one-fifth the power" of Jetson Orin, a vendor claim with no independent verification ([SiliconANGLE](https://siliconangle.com/2026/09/28/physical-ai-custom-chip-producer-sima-ai-raises-150m-at-1-45b-valuation/)).

## Software stack
Palette (full SDK) plus Edgematic, a no-code/low-code builder, on the unified SiMa.ai ONE platform; emphasizes "push-button" porting of existing pipelines. Palette Neat (2026) is what the vendor calls an "industry-first agentic development environment for Physical AI." GitHub: [github.com/sima-ai](https://github.com/sima-ai).

## News (2025-2026)
- Mar 10, 2025: Modalix SoM with Enclustra.
- Jul/Aug 2025: $85M raise (Maverick Capital; StepStone); total then $355M.
- Sep 28, 2026: $150M Series C at $1.45B (co-led by Fidelity Management & Research and Amplify; participants include Dell Technologies Capital, StepStone, AllianceBernstein, Baron Capital and J.P. Morgan), bringing total funding to ~$500M. Proceeds fund Palette Neat and next-gen Modalix silicon targeting 1,000 TOPS (precision not stated) in H1 2028. *([SiliconANGLE](https://siliconangle.com/2026/09/28/physical-ai-custom-chip-producer-sima-ai-raises-150m-at-1-45b-valuation/).)*

Caveat: the "one-click legacy porting" and heterogeneous-pipeline advantages are vendor positioning; no independent Modalix benchmark or MLPerf edge submission was found as of Nov 2026, so test it on your own workload.
