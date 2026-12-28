# Concepts: what Physical AI is

Physical AI is the branch of artificial intelligence concerned with machines that perceive, reason about, and act in the physical world: humanoid and mobile robots, autonomous vehicles, drones, and industrial automation. Physical AI differs from ordinary "edge inference" because the system closes a loop with its environment: it senses, decides, acts, observes the result, and repeats.

## Key terms
| Term | Meaning |
|---|---|
| TOPS | Trillions of operations per second, the usual headline figure for AI chips. It is a peak number and only means something at a stated precision. |
| INT4, INT8, FP4, BF16 | Number formats used for model weights and math. Lower-precision formats give higher TOPS on the same chip, so figures at different precisions are not comparable. |
| NPU | Neural processing unit: a processor block built for the matrix math in neural networks. |
| SoC | System on chip: CPU, accelerator and I/O on one die. |
| IMC | In-memory computing: doing the math inside the memory array, in digital or analog form, to avoid moving data. |
| Memory wall | The time and energy cost of moving data between memory and compute. |
| VLA | Vision-language-action model: takes camera images and an instruction, and outputs robot actions. |
| World model (WFM) | A model that predicts how a physical scene evolves, used to simulate situations and generate training data. |
| World-action model (WAM) | A model that predicts future video and robot actions together. |
| Policy | The model that decides a robot's next action from what it senses. |
| AMR | Autonomous mobile robot, such as a warehouse robot that plans its own route. |

## From software AI to embodied AI
The first wave of modern AI lived entirely in software (text, images, code). Physical AI is the second wave. The same large-model techniques (transformers, diffusion, vision-language models) now drive actuators, wheels and grippers under hard real-time and safety constraints. The model has to run on the machine, because a robot cannot wait on a network round-trip to avoid a collision.

## Cloud vs edge vs embedded
| | Cloud AI | Edge AI | Embedded AI |
|---|---|---|---|
| Where inference runs | Datacenter | On or near the device | Microcontroller or DSP |
| Latency | 10s to 100s of ms | single-digit to low tens of ms | deterministic, often <1 ms |
| Data | leaves the device | stays local | stays local |
| Power | effectively unlimited | watts | milliwatts |

Physical AI spans all three: a robot is trained and simulated in the cloud and deployed at the edge.

## The "three-computer" workflow
Vendors, NVIDIA most explicitly, describe building an intelligent machine as a job for three cooperating computers:

```mermaid
flowchart LR
    TRAIN["1 - Train\nDGX / cloud GPUs\nfoundation & policy models"] --> SIM["2 - Simulate\nOmniverse + Cosmos\nsynthetic data, validation"]
    SIM --> DEPLOY["3 - Deploy\nedge silicon (e.g., Jetson Thor)\non-robot runtime"]
    DEPLOY -. "real-world data" .-> TRAIN
```

1. Train large models on cloud GPUs.
2. Simulate in a physics-accurate world and generate synthetic data for rare or dangerous situations. World foundation models such as [Cosmos](../vla-and-world-models/README.md) are now used for this.
3. Deploy the runtime policy on edge silicon inside the robot.

## Why latency and on-device inference matter
- Control loops need bounded, deterministic latency. High-end platforms target multi-sensor fusion well under ~10 ms.
- Camera and sensor data never has to leave the machine, which helps with privacy.
- Sending decisions instead of raw video saves bandwidth and cost.
- The robot keeps working without a network connection.

## The robotics stack
```mermaid
flowchart LR
    S[Sensors\ncamera, LiDAR, IMU] --> P[Perception\nDNN, SLAM, segmentation]
    P --> F[Fusion / state estimation]
    F --> PL[Planning / navigation]
    PL --> C[Control] --> A[Actuation]
    A -.observe.-> S
```

Next: [architecture-philosophies](../architecture-philosophies/README.md) explains how the silicon differs, and [vla-and-world-models](../vla-and-world-models/README.md) covers the models that now handle the "decide" step.
