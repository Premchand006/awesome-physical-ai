# Awesome Physical AI Resources [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated, vendor-neutral list of resources for Physical AI: company docs, SDKs, edge runtimes, robotics software, robot-learning libraries, world models, courses, papers and benchmarks.

Only authoritative, useful and maintained resources are listed (links checked 2026-11-30). See the [contribution guide](../CONTRIBUTING.md) for the quality bar.

## Contents
- [Company SDKs and docs](#company-sdks-and-docs)
- [Edge inference and compilers](#edge-inference-and-compilers)
- [Model optimization and quantization](#model-optimization-and-quantization)
- [Robotics software](#robotics-software)
- [Visualization and debugging](#visualization-and-debugging)
- [Robot learning and VLA](#robot-learning-and-vla)
- [World models and simulation](#world-models-and-simulation)
- [Low-cost hardware for learning](#low-cost-hardware-for-learning)
- [Courses and books](#courses-and-books)
- [Papers](#papers)
- [Benchmarks and analysis](#benchmarks-and-analysis)
- [Communities and newsletters](#communities-and-newsletters)
- [Other awesome lists](#other-awesome-lists)

## Company SDKs and docs
- [NVIDIA Isaac ROS](https://developer.nvidia.com/isaac/ros) - GPU-accelerated ROS 2 perception for robots.
- [NVIDIA Jetson modules](https://developer.nvidia.com/embedded/jetson-modules) - Orin Nano Super through AGX Thor and the Thor-family T4000.
- [Hailo AI Software Suite](https://hailo.ai/products/hailo-software/hailo-ai-software-suite) - HailoRT, TAPPAS, Dataflow Compiler, and Model Zoo (Hailo is part of Microchip since September 2026).
- [Axelera Voyager SDK](https://github.com/axelera-ai-hub/voyager-sdk) - YAML pipelines on Apache TVM and GStreamer.
- [SiMa.ai Palette](https://github.com/sima-ai) - Software for the MLSoC and Modalix.
- [Qualcomm AI Hub](https://aihub.qualcomm.com) - 150+ pre-optimized models for Snapdragon.
- [Intel OpenVINO](https://docs.openvino.ai) - Inference across Intel CPU, NPU, and GPU.
- [MemryX SDK](https://github.com/memryx) - Open-source runtime and simulator for MX3.
- [Ambarella developer site](https://www.ambarella.com) - CVflow and the Cooper platform.

## Edge inference and compilers
- [TensorRT](https://github.com/NVIDIA/TensorRT) - NVIDIA's SDK for optimized deep-learning inference on NVIDIA GPUs and Jetson.
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) - Python API and runtime for optimized LLM and VLM inference on NVIDIA GPUs.
- [ONNX Runtime](https://onnxruntime.ai) - Cross-platform inference engine for ONNX models with CPU, GPU, and NPU execution providers.
- [LiteRT](https://github.com/google-ai-edge/LiteRT) - Google's on-device inference framework and successor to TensorFlow Lite.
- [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) - Google's open-source runtime for running LLMs on edge devices.
- [ExecuTorch](https://github.com/pytorch/executorch) - PyTorch's on-device runtime for mobile, embedded, and edge targets.
- [Apache TVM](https://github.com/apache/tvm) - Open machine-learning compiler framework for CPUs, GPUs, and accelerators.
- [IREE](https://github.com/iree-org/iree) - MLIR-based compiler and runtime that lowers ML models to edge and datacenter targets.
- [llama.cpp](https://github.com/ggml-org/llama.cpp) - C/C++ LLM inference with GGUF quantization that runs on Jetson, Raspberry Pi, and laptops.
- [AX Engine SGLang](https://github.com/defai-digital/ax-engine-sglang) - Open-source SGLang add-on for speculative decoding on NVIDIA GPUs, including Jetson Thor.
- [MLC LLM](https://github.com/mlc-ai/mlc-llm) - Compiler-based LLM deployment engine for phones, browsers, and edge GPUs.
- [TensorFlow Lite Micro](https://github.com/tensorflow/tflite-micro) - Inference runtime for microcontrollers and other resource-constrained devices.
- [Jetson Containers](https://github.com/dusty-nv/jetson-containers) - Prebuilt ML and robotics containers for Jetson and JetPack.
- [Jetson AI Lab](https://www.jetson-ai-lab.com) - NVIDIA tutorials for running generative AI, VLMs, and robotics models on Jetson.
- [Hailo Apps](https://github.com/hailo-ai/hailo-apps) - Reference AI applications for Hailo accelerators, including Raspberry Pi 5.
- [Qualcomm AI Hub Models](https://github.com/qualcomm/ai-hub-models) - Open-source export and profiling recipes for models optimized for Snapdragon.
- [OpenVINO Notebooks](https://github.com/openvinotoolkit/openvino_notebooks) - Runnable Jupyter tutorials for optimizing and deploying models with OpenVINO.
- [PINTO Model Zoo](https://github.com/PINTO0309/PINTO_model_zoo) - Community repository of models converted to TFLite, ONNX, OpenVINO, and other edge formats.

## Model optimization and quantization
- [NVIDIA Model Optimizer](https://github.com/NVIDIA/Model-Optimizer) - Quantization, pruning, distillation, and sparsity for TensorRT and TensorRT-LLM deployment (formerly TensorRT Model Optimizer).
- [NNCF](https://github.com/openvinotoolkit/nncf) - Neural Network Compression Framework for post-training and training-aware quantization targeting OpenVINO.
- [AIMET](https://github.com/qualcomm/aimet) - Qualcomm's AI Model Efficiency Toolkit for quantization and compression.
- [torchao](https://github.com/pytorch/ao) - PyTorch-native quantization and sparsity for training and inference.

## Robotics software
- [ROS 2 documentation (Lyrical Luth)](https://docs.ros.org/en/lyrical) - Official docs for the current LTS ROS 2 distribution, released May 2026 and supported to May 2031.
- [Nav2](https://docs.nav2.org) - The ROS 2 navigation framework for mobile robots (planners, controllers, behavior trees).
- [MoveIt 2](https://moveit.picknik.ai) - Motion planning, manipulation, and kinematics framework for ROS 2.
- [ros2_control](https://control.ros.org) - Hardware abstraction and real-time controller framework for ROS 2.
- [micro-ROS](https://micro.ros.org) - ROS 2 on microcontrollers via a DDS-XRCE bridge.
- [Open-RMF](https://www.open-rmf.org) - Open-source framework for multi-robot fleet management and interoperability.
- [Pinocchio](https://github.com/stack-of-tasks/pinocchio) - Fast rigid-body dynamics and analytical derivatives for robotics.

## Visualization and debugging
- [Rerun](https://github.com/rerun-io/rerun) - SDK and viewer for logging, visualizing, and querying multimodal robotics data.
- [Foxglove SDK](https://github.com/foxglove/foxglove-sdk) - Log and visualize multimodal data for robotics and Physical AI in Foxglove.
- [PlotJuggler](https://github.com/PlotJuggler/PlotJuggler) - Time-series visualization tool with ROS 2, MCAP, and CSV support.

## Robot learning and VLA
- [LeRobot](https://github.com/huggingface/lerobot) - Hugging Face's open robot-learning library (ACT, Diffusion Policy, pi0/pi0.5, SmolVLA, GR00T N1.7, world-model policies).
- [openpi](https://github.com/Physical-Intelligence/openpi) - Open pi0, pi0-FAST, and pi0.5 weights and code under Apache-2.0.
- [Isaac GR00T](https://github.com/NVIDIA/Isaac-GR00T) - NVIDIA's open humanoid foundation models (N1.7 permits commercial use).
- [OpenVLA](https://github.com/openvla/openvla) - Open 7B vision-language-action model.
- [Open X-Embodiment](https://robotics-transformer-x.github.io) - The cross-robot dataset behind modern VLAs.
- [VLA and Policies for Robots](https://learnopencv.com/vision-language-action-models-lerobot-policy) - LearnOpenCV conceptual primer on VLA plus diffusion policies.

## World models and simulation
- [NVIDIA Cosmos](https://www.nvidia.com/en-us/ai/cosmos) - World foundation models for Physical AI (Cosmos 3 open omnimodel plus Reason 2).
- [NVIDIA Cosmos on GitHub](https://github.com/nvidia-cosmos) - Open model weights and tooling.
- [Isaac Lab Newton integration](https://isaac-sim.github.io/IsaacLab/main/source/experimental-features/newton-physics-integration) - Experimental GPU physics backend built on MuJoCo Warp in Isaac Lab 3.0 beta.

## Low-cost hardware for learning
- [SO-ARM100 / SO-101](https://github.com/TheRobotStudio/SO-ARM100) - Open-source low-cost robot arm designed with Hugging Face for LeRobot.
- [LeKiwi](https://github.com/SIGRobotics-UIUC/LeKiwi) - Low-cost mobile manipulator that puts an SO-101 arm on an omnidirectional base.
- [Reachy Mini](https://github.com/pollen-robotics/reachy_mini) - Open-source expressive desktop robot from Pollen Robotics and Hugging Face with a Python SDK.
- [ALOHA 2](https://aloha-2.github.io) - Low-cost bimanual teleoperation hardware behind ACT and many VLA datasets (reference design; original repos unmaintained since 2024).

## Courses and books
- [Hugging Face Robotics Course](https://huggingface.co/learn/robotics-course) - Free course on robot learning with LeRobot (units on RL, imitation, and foundation models still in progress).
- [Robot Learning: A Tutorial](https://huggingface.co/spaces/lerobot/robot-learning-tutorial) - LeRobot team's long-form tutorial from RL and imitation learning to VLAs.
- [Stanford CS 224R](https://cs224r.stanford.edu) - Deep RL course covering imitation learning, offline RL, sim-to-real, and RL for VLAs.
- [Berkeley CS 285](https://rail.eecs.berkeley.edu/deeprlcourse) - Sergey Levine's deep reinforcement learning course with public lectures.
- [Underactuated Robotics](https://underactuated.mit.edu) - Russ Tedrake's MIT course text on nonlinear dynamics and control, with runnable Drake notebooks.
- [Robotic Manipulation](https://manipulation.mit.edu) - Russ Tedrake's MIT course text on perception, planning, and control for manipulation.
- [Modern Robotics](https://hades.mech.northwestern.edu/index.php/Modern_Robotics) - Lynch and Park's textbook with free PDF, videos, and code library.
- [Machine Learning Systems](https://mlsysbook.ai) - Open textbook on engineering ML systems from TinyML to deployment, with a planned Physical AI volume.
- [HarvardX Tiny Machine Learning](https://www.edx.org/certificates/professional-certificate/harvardx-tiny-machine-learning) - Three-course edX certificate on deploying ML to microcontrollers.

## Papers
A longer list of 215 papers, with venue, citations and code, is in [papers by scenario](../papers/README.md).

- [Cosmos World Foundation Model Platform (arXiv 2501.03575)](https://arxiv.org/abs/2501.03575) - The WFM platform paper.
- [OpenVLA (arXiv 2406.09246)](https://arxiv.org/abs/2406.09246) - Open VLA outperforming larger closed models.
- [Cosmos-Predict 2.5 (arXiv 2511.00062)](https://arxiv.org/abs/2511.00062) - Unified flow-based world generation.
- [Gemini Robotics 1.5 (arXiv 2510.03342)](https://arxiv.org/abs/2510.03342) - Thinking VLA with cross-embodiment motion transfer.
- [X-VLA (arXiv 2510.10274)](https://arxiv.org/abs/2510.10274) - Soft-prompted 0.9B cross-embodiment VLA.
- [pi0.7 (arXiv 2604.15483)](https://arxiv.org/abs/2604.15483) - Steerable generalist robot policy.
- [Isaac Lab (arXiv 2511.04831)](https://arxiv.org/abs/2511.04831) - GPU-accelerated robot learning framework.
- [Robot Learning tutorial paper (arXiv 2510.12403)](https://arxiv.org/abs/2510.12403) - Hugging Face LeRobot team's tutorial from RL to VLAs.
- [A Survey on Vision-Language-Action Models for Embodied AI (arXiv 2405.14093)](https://arxiv.org/abs/2405.14093) - Early, widely used VLA taxonomy.
- [A Comprehensive Survey on World Models for Embodied AI (arXiv 2510.16732)](https://arxiv.org/abs/2510.16732) - Taxonomy of world models for embodied agents.
- [From World Models to World Action Models (arXiv 2607.00836)](https://arxiv.org/abs/2607.00836) - Concise tutorial on world-action models for robotics.
- [RoboHarness (arXiv 2610.14018)](https://arxiv.org/abs/2610.14018) - Reports a simple harness outperforming VLA and world-action models.

## Benchmarks and analysis
- [CNX Software](https://www.cnx-software.com) - Independent hands-on reviews of edge AI hardware.
- [Phoronix](https://www.phoronix.com) - Independent Linux and accelerator benchmarking.
- [MLPerf Inference](https://github.com/mlcommons/inference) - Reference implementations for the MLCommons inference benchmark, including the edge category.
- [MLPerf Tiny](https://github.com/mlcommons/tiny) - MLCommons benchmark suite for ultra-low-power ML on microcontrollers.
- [RoboCasa365 leaderboard](https://robocasa.ai/leaderboard) - Household mobile-manipulation benchmark results across policies.
- [RoboCasa365 (arXiv 2603.04356)](https://arxiv.org/abs/2603.04356) - Large-scale simulation framework for training and benchmarking generalist robots.
- [LIBERO-Plus (arXiv 2510.13626)](https://arxiv.org/abs/2510.13626) - Robustness analysis of VLA models under seven perturbation types.
- [RoboArena (arXiv 2506.18123)](https://arxiv.org/abs/2506.18123) - Crowd-sourced, double-blind real-world policy evaluation.

## Communities and newsletters
- [Open Robotics Discourse](https://discourse.openrobotics.org) - Official ROS and Gazebo forum with release announcements and weekly ROS News.
- [Robotics Stack Exchange](https://robotics.stackexchange.com) - Q&A site that is now the main venue for ROS questions.
- [Weekly Robotics](https://www.weeklyrobotics.com) - Long-running weekly newsletter on robotics news, research, and open-source projects.
- [RoboPapers](https://robopapers.substack.com) - Podcast and newsletter with author interviews on new robot-learning papers.
- [It Can Think!](https://itcanthink.substack.com) - Chris Paxton's newsletter on robot learning, embodied AI, and the robotics industry.
- [EDGE AI Foundation](https://www.edgeaifoundation.org) - Nonprofit community (formerly the tinyML Foundation) running edge AI talks and education.
- [Conference on Robot Learning](https://www.corl.org) - Premier venue for robot learning research.

## Other awesome lists
- [Awesome Robotics Libraries](https://github.com/jslee02/awesome-robotics-libraries) - Curated list of robotics libraries and software.
- [Embodied AI Paper List](https://github.com/HCPLab-SYSU/Embodied_AI_Paper_List) - Paper list accompanying the HCPLab embodied AI survey.
- [Awesome LLM Robotics](https://github.com/GT-RIPL/Awesome-LLM-Robotics) - Papers using large language and multimodal models for robotics and RL.
- [Embodied-AI-Guide](https://github.com/TianxingChen/Embodied-AI-Guide) - Large community-maintained embodied AI study guide (mostly Chinese).

---

*Found a great resource or a dead link? Open a PR following the contribution guide linked above.*
