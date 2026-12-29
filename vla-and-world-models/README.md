# VLA models and world foundation models

Three families of models drive robots in Physical AI, running on the silicon covered in [companies](../companies/README.md). Vision-Language-Action (VLA) models turn perception and instructions into robot actions. World foundation models (WFMs) simulate physical reality to train and test those policies. World-action models (WAMs), which appeared as a family in 2026, combine the two and predict future video and robot actions together.

## Vision-Language-Action (VLA) models
A VLA takes camera images and a natural-language instruction and outputs robot actions. It combines a vision-language model's understanding of the scene with a control policy's motor skill: perceive, reason, act. Most pair a VLM for semantics with a diffusion or transformer policy for precise, continuous motion. LearnOpenCV's [Vision Language Action Models (VLA) & Policies for Robots](https://learnopencv.com/vision-language-action-models-lerobot-policy/) is a good introduction.

### VLA and policy models (verified as of 2026-11-30)
The license now matters more than whether a model is "open", so this table gives the license or access route instead of a yes/no column. Benchmark numbers are self-reported by each lab and are not directly comparable.

| Model | Org, date | Params | License / access | Note | Source |
|---|---|---|---|---|---|
| RT-2 | Google DeepMind, 2023 | large | Closed | first widely known VLA | [arXiv 2307.15818](https://arxiv.org/abs/2307.15818) |
| OpenVLA | Stanford and collaborators, 2024 | 7B | Open weights and code (see repo) | trained on 970k Open-X demos; beats RT-2-X (55B) by 16.5% with 7× fewer params, per the paper | [arXiv 2406.09246](https://arxiv.org/abs/2406.09246) |
| OpenVLA-OFT | Stanford-led, Feb 2025 | 7B | Code MIT; weights under the Llama 2 Community License | continuous action chunks lifted LIBERO from 76.5 to 97.1 | [Voxel51](https://voxel51.com/blog/vla-models-compared) |
| π0 / π0-FAST / π0.5 | Physical Intelligence, 2024-25 | π0: 3.3B | Apache-2.0 (openpi) | flow-based; π0.5 scores 96.85-97.5 on LIBERO | [openpi](https://github.com/Physical-Intelligence/openpi) |
| π0.6 / π\*0.6 / π0.7 | Physical Intelligence, Nov 2025 (π0.6, per secondary sources) to Apr 16, 2026 (π0.7) | undisclosed | Closed; served through the Pi API beta (since Oct 13, 2026) | RL from experience ("Recap"); π0.7 is a "steerable" generalist | [arXiv 2604.15483](https://arxiv.org/abs/2604.15483); [Unite.ai](https://unite.ai/physical-intelligence-opens-pi-api-beta-for-robot-foundation-models) |
| Octo | open, 2024 | small | Open weights and code (see repo) | generalist manipulation transformer | [arXiv 2405.12213](https://arxiv.org/abs/2405.12213) |
| Diffusion Policy | 2023 | small | Open code | diffusion over action sequences | [arXiv 2303.04137](https://arxiv.org/abs/2303.04137) |
| ACT | 2023 | ~80M | Open code | Action Chunking Transformer | [arXiv 2304.13705](https://arxiv.org/abs/2304.13705) |
| SmolVLA | Hugging Face, Jun 2025 | 450M | Apache-2.0 | LIBERO 87.3 (a saturated benchmark, see below); 15-30 Hz on one RTX 4090 | [HF blog](https://huggingface.co/blog/smolvla) |
| X-VLA-0.9B | Tsinghua AIR et al., Oct 2025 (ICLR 2026) | 0.9B | Apache-2.0 (HF model cards) | soft-prompt cross-embodiment; won the AgiBot World Challenge at IROS 2025 | [arXiv 2510.10274](https://arxiv.org/abs/2510.10274) |
| MolmoAct 2 | Ai2, May 2026 | 5B | Apache-2.0, open data | LIBERO 97.2-98.25 | [Voxel51](https://voxel51.com/blog/vla-models-compared) |
| Isaac GR00T N1 / N1.5 | NVIDIA, 2025 | 2.2B | NVIDIA license, non-commercial | humanoid foundation policy; Eagle VLM backbone | [Voxel51](https://voxel51.com/blog/vla-models-compared) |
| Isaac GR00T N1.6 | NVIDIA, announced around CoRL 2025 (sources give different release dates) | 3B | NVIDIA license, non-commercial | full-body control; uses Cosmos Reason | [NVIDIA Newsroom](https://nvidianews.nvidia.com/news/nvidia-accelerates-robotics-research-and-development-with-new-open-models-and-simulation-libraries) |
| Isaac GR00T N1.7 | NVIDIA, Apr 2026 | 3B | NVIDIA Open Model License, commercial use allowed (the first GR00T that allows it) | Cosmos-Reason2-2B backbone with a flow-matching head; replaces N1.5 in LeRobot | [GitHub](https://github.com/NVIDIA/Isaac-GR00T) |
| GR00T 2 (Turbo 2B) | NVIDIA, Nov 2026 | full model undisclosed | Code "available in December" 2026; weights and license not announced | world-action model; 124 ms per prediction on Jetson AGX Thor (Unitree G1) | [project page](https://research.nvidia.com/labs/gear/gr00t-2) |
| Gemini Robotics 1.5, 2, 2.5 | Google DeepMind, Sep 2025 to Nov 2026 | undisclosed | Closed; the ER models are available through the Gemini API and AI Studio, the VLA and On-Device models to partners only | "thinking" VLA (1.5); whole-body humanoid control (2) | [arXiv 2510.03342](https://arxiv.org/abs/2510.03342); [DeepMind](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots) |
| Helix / Helix 02 / Helix 2.5 | Figure, Feb 2025 / 2026 / Sep 17, 2026 | v1: 7B VLM + 80M policy | Closed | dual-system; Figure's BMW page calls the deployed model "Helix 02"; Helix 2.5 reported 56% zero-shot success in 30 unseen homes | [TechRepublic](https://www.techrepublic.com/article/news-figure-helix-2-5-30-homes-56-percent); [Figure](https://www.figure.ai/news/f-03-at-bmw) |
| Alpamayo 2 Super (driving, for context) | NVIDIA, Aug 2026 | 34B | OpenMDW-1.1 | driving VLA that outputs a trajectory and reasoning text | [Voxel51](https://voxel51.com/blog/vla-models-compared) |

Closed models in 2026: Gemini Robotics-ER 1.6 came out on Apr 14, 2026. Gemini Robotics 2 (Jul 30, 2026) added whole-body control on Apptronik Apollo 2, with only ER 2 broadly available ([The Robot Report](https://www.therobotreport.com/google-deepmind-says-gemini-robotics-2-enables-full-body-control)). Gemini Robotics 2.5 (~Nov 11, 2026) is rolling out to Agile Robots, Apptronik and Boston Dynamics, with a reported 96% success rate on a Mercedes-Benz parts-packing proof of concept ([SiliconANGLE](https://siliconangle.com/2026/11/11/google-deepmind-releases-new-advanced-robotics-ai-model-and-next-generation-gene-prediction-model)).

### Three design styles
- Single-network VLA (RT-2, OpenVLA, π0): one network maps pixels and text to actions. π0-class models are now often given RL post-training.
- Dual system (Figure Helix; Gemini Robotics ER plus VLA): a slow "System 2" model plans and a fast "System 1" policy handles high-rate control, loosely like fast and slow thinking in people.
- World-action model (GR00T 2, FastWAM, LingBot-VA): one model predicts future video and action chunks together, so imagining the outcome and choosing the action are the same computation. NVIDIA now has a [glossary entry](https://www.nvidia.com/en-us/glossary/world-action-model) for the category, and a tutorial survey covers it ([arXiv 2607.00836](https://arxiv.org/abs/2607.00836)).

### Trends (late 2026)
- Flow matching is now the usual action head. New open models use small VLM backbones with flow-matching or diffusion action heads (GR00T N1.7 pairs Cosmos-Reason2-2B with flow matching). Discrete action tokens remain mainly in RT-2 and π0-FAST ([LeRobot v0.6.0](https://huggingface.co/blog/lerobot-release-v060); [Voxel51](https://voxel51.com/blog/vla-models-compared)).
- LIBERO is saturated. Top open models report 96-98% (OpenVLA-OFT 97.1, π0.5 96.85-97.5, MolmoAct 2 97.2-98.25), so it no longer tells them apart. More useful benchmarks: LIBERO-Plus, a robustness suite that perturbs camera, lighting, layout, language, initial state, background and sensor noise ([arXiv 2510.13626](https://arxiv.org/abs/2510.13626)); RoboCasa365, household mobile manipulation at scale (ICLR 2026; [arXiv 2603.04356](https://arxiv.org/abs/2603.04356); [leaderboard](https://robocasa.ai/leaderboard)); and RoboArena, crowd-sourced double-blind pairwise evaluation on real robots ([arXiv 2506.18123](https://arxiv.org/abs/2506.18123)).
- Closed labs moved to APIs and NVIDIA moved to permissive licenses. Physical Intelligence serves its newest models only through the Pi API, and Google offers only the ER models through the Gemini API. NVIDIA's GR00T N1.7 allows commercial use, and Cosmos 3 and Alpamayo 2 use OpenMDW 1.1.
- Reasons for doubt: "RoboHarness" reports a simple harness outperforming VLA and world-action models ([arXiv 2610.14018](https://arxiv.org/abs/2610.14018)); NVIDIA's GR00T 2 results do not name the 50 test tasks ([TechTimes](https://www.techtimes.com/articles/330365/20261110/nvidia-gr00t-2-robot-model-reports-95-success-while-leaving-50-test-tasks-unnamed.htm)); and the Helix 2.5 scaling claim measured action-prediction loss, not task completion ([TechRepublic](https://www.techrepublic.com/article/news-figure-helix-2-5-30-homes-56-percent)).

### LeRobot, the open robot-learning library
[LeRobot](https://github.com/huggingface/lerobot) from Hugging Face is the most widely used open library for robot learning. It implements ACT, Diffusion Policy, VQ-BeT, π0/π0.5/π0-FAST, SmolVLA and GR00T, and ships datasets and pretrained checkpoints. Version 0.6.0 (Jul 7, 2026) added world-model policies (VLA-JEPA, LingBot-VA, FastWAM), GR00T N1.7 (replacing N1.5), MolmoAct 2, EO-1 and EVO1. It also added a unified reward-model API, the `lerobot-rollout` deployment CLI with Real-Time Chunking and a DAgger strategy, and depth and language annotations in the dataset format ([HF blog](https://huggingface.co/blog/lerobot-release-v060)). It is the quickest way to get a real policy running.

## World foundation models (WFMs)
A world model learns how physical reality behaves so it can predict future states and generate synthetic training data, including rare or dangerous situations a robot can't safely meet for real.

### NVIDIA Cosmos
Cosmos 3 (Jun 1, 2026) replaced the separate model families with one open "omnimodel" for vision reasoning, world generation and action prediction. It comes in Nano (16B) and Super (64B) sizes, with derived models that include a robot policy (Nano-Policy-DROID), and is released under OpenMDW 1.1 ([NVIDIA Newsroom](https://nvidianews.nvidia.com/news/nvidia-launches-cosmos-3-the-open-frontier-foundation-model-for-physical-ai); [NVIDIA blog](https://blogs.nvidia.com/blog/cosmos-3-physical-ai-open-world-foundation-model)). The Cosmos-Predict 2.5 repository now tells users to move to Cosmos 3 ([GitHub](https://github.com/nvidia-cosmos/cosmos-predict2.5)). Cosmos Reason 2 (2B and 8B open reasoning VLMs) is still separate and is the backbone of GR00T N1.7 ([HF Cosmos-Reason2-2B](https://huggingface.co/nvidia/Cosmos-Reason2-2B)).

Background: the 2025 platform had three families ([nvidia.com/en-us/ai/cosmos](https://www.nvidia.com/en-us/ai/cosmos/); platform paper [arXiv 2501.03575](https://arxiv.org/abs/2501.03575), Jan 7, 2025):
- Predict generated future world states or video from text, image or video.
- Transfer turned structured inputs (segmentation, depth) into photoreal synthetic data (Sim2Real and Real2Real).
- Reason did vision-language reasoning over physical scenes.

Cosmos-Predict 2.5 ([arXiv 2511.00062](https://arxiv.org/abs/2511.00062)) merged Text2World, Image2World and Video2World into one flow-based architecture at 2B and 14B, trained on ~200M curated clips. Cosmos-Transfer 2.5 was ~3.5× smaller than Transfer1 with higher fidelity. Both were released under the NVIDIA Open Model License ([github.com/nvidia-cosmos](https://github.com/nvidia-cosmos)).

### Google DeepMind Genie
Genie 4 (Oct 27, 2026) is a real-time interactive world model with simulated physics, released as a research preview for trusted testers. It is used inside Gemini Robotics research, and no benchmarks have been published ([The New Stack](https://thenewstack.io/genie-4-world-model)). This comes from trade press; the DeepMind announcement was not checked for this review.

## World-action models (WAMs)
- GR00T 2 (NVIDIA, Nov 2026): a diffusion transformer denoises future video and action chunks together, and small per-robot heads turn them into motor commands. NVIDIA reports 40% zero-shot success on 50 tasks the target robot had not seen, and 95% after five demos (a 30-minute LoRA fine-tune). These are vendor figures, and the tasks are not named. Code is due in December 2026; weights and license have not been announced ([project page](https://research.nvidia.com/labs/gear/gr00t-2)).
- In LeRobot v0.6.0: FastWAM (skips imagining the future at inference time), LingBot-VA (an autoregressive video-action model) and VLA-JEPA (predicts future latents during training only) ([HF blog](https://huggingface.co/blog/lerobot-release-v060)).
- Cosmos 3 also outputs actions (Nano-Policy-DROID), so the line between WFMs and WAMs is blurring.

## Data and simulation
- Human video at the 100k-hour scale. GR00T 2 was trained on 402,730 hours of first-person human video (a 100K-hour public subset, *Human-1M-100K*, is linked from the project page), 10,184 hours of UMI handheld-gripper demos across 2,897 tasks, and 23,500 hours of robot teleoperation ([GR00T 2 project](https://research.nvidia.com/labs/gear/gr00t-2)). Open X-Embodiment, DROID and AgiBot World are still the main open robot datasets; X-VLA was pretrained on 290K episodes from DROID, RoboMind and AgiBot ([arXiv 2510.10274](https://arxiv.org/abs/2510.10274)).
- The LeRobot dataset format in v0.6.0 added 12-bit depth video, built-in language annotations (`lerobot-annotate`) and about 2× faster loading ([HF blog](https://huggingface.co/blog/lerobot-release-v060)).
- Newton physics. Newton is an open-source GPU physics engine built on NVIDIA Warp and run by the Linux Foundation, with MuJoCo Warp as its main rigid-body backend. It ships as an experimental backend in the Isaac Lab 3.0 beta, which can run Newton without Isaac Sim ([Isaac Lab docs](https://isaac-sim.github.io/IsaacLab/main/source/experimental-features/newton-physics-integration); Isaac Lab paper [arXiv 2511.04831](https://arxiv.org/abs/2511.04831)).

## Running them on a robot
- [Robot policy speed on real boards](on-device-benchmarks.md): published latency, power and memory on Jetson, and who measured each figure.
- [When a trained policy fails on the robot](troubleshooting.md): a checklist from issue threads and papers.

## Papers
The research behind these models, from RT-1 to the 2026 conference award winners, is listed in [papers by scenario](../papers/README.md).

## How it fits the three-computer workflow
WFMs drive the simulate stage (synthetic data and validation). VLAs are the policies trained there and then deployed on edge silicon in the deploy stage. World-action models fold both into one network that can run on robot-class hardware (GR00T 2 Turbo on Jetson AGX Thor). See [concepts](../concepts/README.md) and [applications](../applications/README.md).

> Note: this field changes every month. Treat the tables as a 2026-11-30 snapshot, and check the latest checkpoints and licenses in LeRobot or on each model card before building.
