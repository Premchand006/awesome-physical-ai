# VLA Models & World Foundation Models

The silicon in [companies](../companies/README.md) is the body; these models are the brain. Through 2025 two model families defined the frontier of Physical AI: **Vision-Language-Action (VLA)** models, which turn perception + instructions into robot actions, and **World Foundation Models (WFMs)**, which simulate physical reality to train and validate those policies. In 2026 a third family appeared that merges the two: **world-action models (WAMs)**, which predict future video and robot actions jointly.

## Vision-Language-Action (VLA) models
A VLA takes camera images and a natural-language instruction and outputs **robot actions** — it fuses a vision-language model's understanding with a control policy's dexterity. Conceptually: *perceive → reason → act*, often combining a VLM (semantics) with a diffusion or transformer **policy** (precise, continuous motion). A solid primer is LearnOpenCV's [Vision Language Action Models (VLA) & Policies for Robots](https://learnopencv.com/vision-language-action-models-lerobot-policy/).

### Notable VLA & policy models (verified, as of 2026-11-30)
**Licensing is now the meaningful axis**, so this table gives the license or access route rather than a yes/no "open" tick. Benchmark numbers are self-reported by each lab and are not directly comparable.

| Model | Org, date | Params | License / access | Note | Source |
|---|---|---|---|---|---|
| **RT-2** | Google DeepMind, 2023 | large | Closed | established the VLA paradigm | [arXiv 2307.15818](https://arxiv.org/abs/2307.15818) |
| **OpenVLA** | Stanford/collab, 2024 | 7B | Open weights and code (see repo) | trained on 970k Open-X demos; beats RT-2-X (55B) by 16.5% with 7× fewer params (per the paper) | [arXiv 2406.09246](https://arxiv.org/abs/2406.09246) |
| **OpenVLA-OFT** | Stanford-led, Feb 2025 | 7B | Code MIT; weights Llama 2 Community License | continuous action chunks lifted LIBERO from 76.5 to 97.1 | [Voxel51](https://voxel51.com/blog/vla-models-compared) |
| **π0 / π0-FAST / π0.5** | Physical Intelligence, 2024–25 | π0: 3.3B | **Apache-2.0** (openpi) | flow-based; π0.5 LIBERO 96.85–97.5 | [openpi](https://github.com/Physical-Intelligence/openpi) |
| **π0.6 / π\*0.6 / π0.7** | Physical Intelligence, Nov 2025 (π0.6, per secondary sources) – Apr 16, 2026 (π0.7) | undisclosed | **Closed**; served via the **Pi API beta** (since Oct 13, 2026) | RL from experience ("Recap"); π0.7 is a "steerable" generalist | [arXiv 2604.15483](https://arxiv.org/abs/2604.15483); [Unite.ai](https://unite.ai/physical-intelligence-opens-pi-api-beta-for-robot-foundation-models) |
| **Octo** | open, 2024 | small | Open weights and code (see repo) | generalist manipulation transformer | [arXiv 2405.12213](https://arxiv.org/abs/2405.12213) |
| **Diffusion Policy** | 2023 | small | Open code | diffusion over action sequences | [arXiv 2303.04137](https://arxiv.org/abs/2303.04137) |
| **ACT** | 2023 | ~80M | Open code | Action Chunking Transformer | [arXiv 2304.13705](https://arxiv.org/abs/2304.13705) |
| **SmolVLA** | Hugging Face, Jun 2025 | 450M | Apache-2.0 | LIBERO 87.3 (a saturated benchmark — see below); 15–30 Hz on one RTX 4090 | [HF blog](https://huggingface.co/blog/smolvla) |
| **X-VLA-0.9B** | Tsinghua AIR et al., Oct 2025 (ICLR 2026) | 0.9B | Apache-2.0 (HF model cards) | soft-prompt cross-embodiment; won the AgiBot World Challenge @ IROS 2025 | [arXiv 2510.10274](https://arxiv.org/abs/2510.10274) |
| **MolmoAct 2** | Ai2, May 2026 | 5B | Apache-2.0, open data | LIBERO 97.2–98.25 | [Voxel51](https://voxel51.com/blog/vla-models-compared) |
| **Isaac GR00T N1 / N1.5** | NVIDIA, 2025 | 2.2B | NVIDIA license, **non-commercial** | humanoid foundation policy; Eagle VLM backbone | [Voxel51](https://voxel51.com/blog/vla-models-compared) |
| **Isaac GR00T N1.6** | NVIDIA, announced around CoRL 2025 (release dates conflict across sources) | 3B | NVIDIA license, non-commercial | full-body control; integrates Cosmos Reason | [NVIDIA Newsroom](https://nvidianews.nvidia.com/news/nvidia-accelerates-robotics-research-and-development-with-new-open-models-and-simulation-libraries) |
| **Isaac GR00T N1.7** | NVIDIA, Apr 2026 | 3B | NVIDIA Open Model License, **commercial use allowed** (first GR00T to allow it) | Cosmos-Reason2-2B backbone + flow-matching head; replaces N1.5 in LeRobot | [GitHub](https://github.com/NVIDIA/Isaac-GR00T) |
| **GR00T 2** (Turbo 2B) | NVIDIA, Nov 2026 | full model undisclosed | Code "available in December" 2026; **weights and license not announced** | world-action model; 124 ms per prediction on Jetson AGX Thor (Unitree G1) | [project page](https://research.nvidia.com/labs/gear/gr00t-2) |
| **Gemini Robotics 1.5 → 2 → 2.5** | Google DeepMind, Sep 2025 – Nov 2026 | undisclosed | **Closed**; ER models via Gemini API / AI Studio; VLA and On-Device partner-only | "thinking" VLA (1.5); whole-body humanoid control (2) | [arXiv 2510.03342](https://arxiv.org/abs/2510.03342); [DeepMind](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots) |
| **Helix / Helix 02 / Helix 2.5** | Figure, Feb 2025 / 2026 / Sep 17, 2026 | v1: 7B VLM + 80M policy | **Closed** | dual-system; Figure's BMW page calls the deployed model "Helix 02"; Helix 2.5 reported 56% zero-shot success in 30 unseen homes | [TechRepublic](https://www.techrepublic.com/article/news-figure-helix-2-5-30-homes-56-percent); [Figure](https://www.figure.ai/news/f-03-at-bmw) |
| **Alpamayo 2 Super** *(driving, context)* | NVIDIA, Aug 2026 | 34B | OpenMDW-1.1 | driving VLA: trajectory + reasoning text | [Voxel51](https://voxel51.com/blog/vla-models-compared) |

**Closed-model timeline (2026):** Gemini Robotics-ER 1.6 (Apr 14, 2026); **Gemini Robotics 2** (Jul 30, 2026) brought whole-body control on Apptronik Apollo 2, with only ER 2 broadly available ([The Robot Report](https://www.therobotreport.com/google-deepmind-says-gemini-robotics-2-enables-full-body-control)); **Gemini Robotics 2.5** (~Nov 11, 2026) is rolling out to Agile Robots, Apptronik and Boston Dynamics, with a reported 96% success on a Mercedes-Benz parts-packing proof of concept ([SiliconANGLE](https://siliconangle.com/2026/11/11/google-deepmind-releases-new-advanced-robotics-ai-model-and-next-generation-gene-prediction-model)).

### Three design styles
- **Single-network VLA** (RT-2, OpenVLA, π0): one network maps pixels+text → actions. π0-class models are now commonly paired with RL post-training.
- **Dual system** (Figure Helix; Gemini Robotics ER + VLA): a slow "System-2" reasoner plans, and a fast "System-1" policy handles high-rate control — mirroring human fast/slow cognition.
- **World-action model (WAM)** (GR00T 2, FastWAM, LingBot-VA): one model jointly predicts **future video and action chunks**, so "imagining" the outcome and choosing the action are the same computation. NVIDIA now has a [glossary entry](https://www.nvidia.com/en-us/glossary/world-action-model) for the category, and a tutorial survey covers it ([arXiv 2607.00836](https://arxiv.org/abs/2607.00836)).

### Trends to know (late 2026)
- **Flow matching won the action head.** New open models converge on small VLM backbones with flow-matching or diffusion action heads (GR00T N1.7: Cosmos-Reason2-2B + flow matching); discrete action tokens survive mainly in RT-2 and π0-FAST ([LeRobot v0.6.0](https://huggingface.co/blog/lerobot-release-v060); [Voxel51](https://voxel51.com/blog/vla-models-compared)).
- **LIBERO is saturated.** Top open models report 96–98% (OpenVLA-OFT 97.1, π0.5 96.85–97.5, MolmoAct 2 97.2–98.25), so it no longer separates them. Better differentiators: **LIBERO-Plus**, a robustness suite that perturbs camera, lighting, layout, language, initial state, background and sensor noise ([arXiv 2510.13626](https://arxiv.org/abs/2510.13626)); **RoboCasa365**, household mobile manipulation at scale (ICLR 2026; [arXiv 2603.04356](https://arxiv.org/abs/2603.04356); [leaderboard](https://robocasa.ai/leaderboard)); and **RoboArena**, crowd-sourced double-blind real-world pairwise evaluation ([arXiv 2506.18123](https://arxiv.org/abs/2506.18123)).
- **Closed labs moved to APIs; NVIDIA moved to permissive licenses.** Physical Intelligence serves its newest models only through the Pi API, and Google exposes only the ER models via the Gemini API, while NVIDIA's GR00T N1.7 allows commercial use and Cosmos 3 / Alpamayo 2 use OpenMDW 1.1.
- **Healthy scepticism:** "RoboHarness" reports a simple harness outperforming VLA and world-action models ([arXiv 2610.14018](https://arxiv.org/abs/2610.14018)); NVIDIA's GR00T 2 results do not name the 50 test tasks ([TechTimes](https://www.techtimes.com/articles/330365/20261110/nvidia-gr00t-2-robot-model-reports-95-success-while-leaving-50-test-tasks-unnamed.htm)); and the Helix 2.5 scaling claim measured action-prediction loss, not task completion ([TechRepublic](https://www.techrepublic.com/article/news-figure-helix-2-5-30-homes-56-percent)).

### LeRobot — the open robot-learning hub
**[LeRobot](https://github.com/huggingface/lerobot)** (Hugging Face) is the de-facto open library for robot learning, with implementations of **ACT, Diffusion Policy, VQ-BeT, π0/π0.5/π0-FAST, SmolVLA and GR00T**, plus datasets and pretrained checkpoints. **v0.6.0 (Jul 7, 2026)** added world-model policies (VLA-JEPA, LingBot-VA, FastWAM), **GR00T N1.7** (replacing N1.5), MolmoAct 2, EO-1 and EVO1; a unified reward-model API; the `lerobot-rollout` deployment CLI with Real-Time Chunking and a DAgger strategy; and depth plus language annotations in the dataset format ([HF blog](https://huggingface.co/blog/lerobot-release-v060)). It is the fastest on-ramp to running a real policy.

## World Foundation Models (WFMs)
A **world model** learns the dynamics of physical reality so it can **predict** future states and **generate synthetic training data** — covering rare or dangerous situations a robot can't safely encounter for real.

### NVIDIA Cosmos
**Cosmos 3 (Jun 1, 2026)** replaced the separate model families with **one open "omnimodel"** for vision reasoning, world generation and action prediction, in **Nano (16B)** and **Super (64B)** sizes, with derivatives including a robot policy (**Nano-Policy-DROID**). It is released under **OpenMDW 1.1** ([NVIDIA Newsroom](https://nvidianews.nvidia.com/news/nvidia-launches-cosmos-3-the-open-frontier-foundation-model-for-physical-ai); [NVIDIA blog](https://blogs.nvidia.com/blog/cosmos-3-physical-ai-open-world-foundation-model)). The Cosmos-Predict 2.5 repository now tells users to migrate to Cosmos 3 ([GitHub](https://github.com/nvidia-cosmos/cosmos-predict2.5)). **Cosmos Reason 2** (2B and 8B open reasoning VLMs) remains separate and is the backbone of GR00T N1.7 ([HF Cosmos-Reason2-2B](https://huggingface.co/nvidia/Cosmos-Reason2-2B)).

*History — the 2025 three-family platform* ([nvidia.com/en-us/ai/cosmos](https://www.nvidia.com/en-us/ai/cosmos/); platform paper [arXiv 2501.03575](https://arxiv.org/abs/2501.03575), Jan 7 2025):
- **Predict** — generate future world states / video from text, image, or video.
- **Transfer** — turn structured inputs (segmentation, depth) into photoreal synthetic data (Sim2Real / Real2Real).
- **Reason** — vision-language reasoning over physical scenes.

**Cosmos-Predict 2.5** ([arXiv 2511.00062](https://arxiv.org/abs/2511.00062)) unified Text2World / Image2World / Video2World on a flow-based architecture (2B & 14B scales, trained on ~200M curated clips); **Cosmos-Transfer 2.5** was ~3.5× smaller than Transfer1 at higher fidelity. Both were released under the NVIDIA Open Model License ([github.com/nvidia-cosmos](https://github.com/nvidia-cosmos)).

### Google DeepMind Genie
**Genie 4 (Oct 27, 2026)** is a real-time interactive world model with simulated physics, released as a research preview for trusted testers; it is being used inside Gemini Robotics research, and no benchmarks have been published ([The New Stack](https://thenewstack.io/genie-4-world-model)). (Sourced to trade press; the DeepMind announcement was not fetched for this review.)

## World-action models (WAMs)
- **GR00T 2 (NVIDIA, Nov 2026):** a diffusion transformer jointly denoises future video and action chunks, with small per-robot heads producing motor commands. NVIDIA reports 40% zero-shot success on 50 tasks unseen on the target robot and 95% with five demos (a 30-minute LoRA fine-tune) — vendor figures, with the tasks unnamed. Code is slated for December 2026; weights and license are not announced ([project page](https://research.nvidia.com/labs/gear/gr00t-2)).
- **In LeRobot v0.6.0:** **FastWAM** (skips future imagination at inference), **LingBot-VA** (autoregressive video-action model) and **VLA-JEPA** (predicts future latents during training only) ([HF blog](https://huggingface.co/blog/lerobot-release-v060)).
- **Cosmos 3** also outputs actions (Nano-Policy-DROID), blurring the WFM/WAM line.

## Data and simulation
- **Human video at 100k-hour scale.** GR00T 2 trained on **402,730 h of egocentric human video** (a 100K-hour public subset, *Human-1M-100K*, is linked from the project page), **10,184 h of UMI handheld-gripper demos** across 2,897 tasks and **23,500 h of robot teleoperation** ([GR00T 2 project](https://research.nvidia.com/labs/gear/gr00t-2)). Open X-Embodiment, DROID and AgiBot World remain core open robot corpora (X-VLA pretrained on 290K episodes from DROID, RoboMind and AgiBot; [arXiv 2510.10274](https://arxiv.org/abs/2510.10274)).
- **LeRobot dataset format v0.6.0** added 12-bit depth video, native language annotations (`lerobot-annotate`) and ~2× faster loading ([HF blog](https://huggingface.co/blog/lerobot-release-v060)).
- **Newton physics.** Newton is an open-source GPU physics engine built on NVIDIA Warp and managed by the Linux Foundation, using **MuJoCo Warp** as its main rigid-body backend. It ships as an **experimental** backend in the **Isaac Lab 3.0 beta**, which can run Newton without Isaac Sim ([Isaac Lab docs](https://isaac-sim.github.io/IsaacLab/main/source/experimental-features/newton-physics-integration); Isaac Lab paper [arXiv 2511.04831](https://arxiv.org/abs/2511.04831)).

## How it fits the three-computer workflow
WFMs power the **simulate** stage (synthetic data + validation); VLAs are the **policies** trained there and then deployed on edge silicon for the **deploy** stage. World-action models collapse the two into one network that can run on robot-class hardware (GR00T 2 Turbo on Jetson AGX Thor). See [concepts](../concepts/README.md) and [applications](../applications/README.md).

> **Note:** the VLA field moves monthly; treat the tables as a 2026-11-30 snapshot and verify the latest checkpoints and licenses in LeRobot or each model card before building.
