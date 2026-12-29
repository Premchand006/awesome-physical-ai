# Robot policy speed on real boards

How fast robot policies run on boards you can put in a robot, and who measured it. This page collects published results as of 2026-12-29. We did not reproduce any of them.

The same policy (π0.5) on the same board (Jetson AGX Thor) is reported at 254 ms and at 19.0 ms. That is about 13 times apart, and the board did not change: the runtime and the number format did. Before you buy a faster board, check what software you would run on the one you have.

## Jetson AGX Thor (128 GB)

| Policy | Runtime | Precision | Latency | Board power | Memory | Measured by |
|---|---|---|---:|---:|---:|---|
| π0.5 | PyTorch eager | BF16 | 254 ms | 68.2 W | 12.4 GB | [ZETIC](https://forums.developer.nvidia.com/t/387191), Oct 2026 |
| π0.5 | PyTorch eager | BF16 | 243.5 ms | n/a | n/a | [ThorInfer](https://github.com/VeryHappyBeaver/ThorInfer), Dec 2026 |
| π0.5 | torch.compile | BF16 | 132 ms | 86.5 W | 11.9 GB | [ZETIC](https://forums.developer.nvidia.com/t/387191), Oct 2026 |
| π0.5 | torch.compile | BF16 | 131.0 ms | n/a | n/a | [ThorInfer](https://github.com/VeryHappyBeaver/ThorInfer), Dec 2026 |
| π0.5 | TensorRT | FP8 + NVFP4 | about 49 ms | n/a | n/a | [NVIDIA](https://forums.developer.nvidia.com/t/387191), Oct 2026 (vendor) |
| π0.5 | ThorInfer | FP8 + NVFP4 | 19.0 ms | n/a | n/a | [ThorInfer](https://github.com/VeryHappyBeaver/ThorInfer), Dec 2026 (its own runtime) |
| GR00T N1.7 | PyTorch eager | BF16 | 109 ms | 65.5 W | 15.6 GB | [ZETIC](https://forums.developer.nvidia.com/t/387191), Oct 2026 |
| SmolVLA | PyTorch eager | BF16 | 197 ms | 43.4 W | 4.22 GB | [ZETIC](https://forums.developer.nvidia.com/t/387191), Oct 2026 |
| SmolVLA | torch.compile | BF16 | 50 ms | 66.9 W | 6.76 GB | [ZETIC](https://forums.developer.nvidia.com/t/387191), Oct 2026 |

## Jetson AGX Orin (64 GB)

| Policy | Runtime | Precision | Latency | Board power | Memory | Measured by |
|---|---|---|---:|---:|---:|---|
| π0.5 | PyTorch eager | BF16 | 949 ms | 28.6 W | n/a | [ZETIC](https://forums.developer.nvidia.com/t/387191), Oct 2026 |
| π0.5 | torch.compile | BF16 | 394 ms | 43.5 W | n/a | [ZETIC](https://forums.developer.nvidia.com/t/387191), Oct 2026 |

## Jetson Orin Nano Super (8 GB)

All rows are from [jetson-orin-nano-vla](https://github.com/eetmie/jetson-orin-nano-vla): TensorRT plus custom kernels, mostly FP16, MAXN_SUPER with pinned clocks, 300-second runs. It uses synthetic camera input and does not drive a robot. The repository has a result file for each row.

| Policy | Cameras | Latency (p50) | Rate | Memory (whole board) |
|---|---:|---:|---:|---:|
| SmolVLA 450M | 2 | 107.55 ms | 9.30 Hz | 1.78 GB |
| GR00T N1.7 3B | 3 (2 frames each) | 273.70 ms | 3.66 Hz | 5.78 GB |
| EVO1 775M (LIBERO) | 2 | 332.77 ms | 3.00 Hz | 2.76 GB |
| X-VLA 0.9B | 3 | 342.59 ms | 2.92 Hz | 3.04 GB |
| π0.5 (LIBERO) | 2 | 438.47 ms | 2.28 Hz | 6.39 GB |

## Before you compare rows

- The setups differ in cameras, checkpoints, denoising steps, software versions and what counts as latency. This is not a ranking.
- ZETIC and ThorInfer ran the stock PyTorch versions separately and landed within about 5% of each other. The 19.0 ms figure comes only from the authors of that runtime.
- ZETIC sells inference optimization and says so in its post. NVIDIA makes the board.
- Memory is measured in different ways: ZETIC counts peak use above idle, including model loading, and the Orin Nano project counts the whole board while running.
- Latency is not control rate. A policy usually returns a chunk of actions, so the robot can move faster than the policy runs. [Real-Time Chunking](https://arxiv.org/abs/2506.07339) computes the next chunk while the current one plays.
- A fast policy can still fail the task. See [when a trained policy fails on the robot](troubleshooting.md).

## What is missing

We have found no comparable public results for Hailo, Axelera, SiMa.ai, Qualcomm or Horizon Robotics boards, for Orin NX, or for the Thor T4000 and T3000 modules. If you know of one, or have measured one yourself, [send it with this form](https://github.com/Premchand006/awesome-physical-ai/issues/new?template=benchmark.yml). A useful report has the board, software versions, power mode, precision, the command you ran and the raw log.

Related: [hardware comparison](../hardware-comparison/README.md), [models and licenses](README.md), [papers on running models on the robot](../papers/README.md#running-models-on-the-robot).
