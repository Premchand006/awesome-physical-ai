# AMD: Ryzen AI Software / Vitis AI (x86 + XDNA 2 NPU)

> AMD's Ryzen AI Embedded P100/X100 (CES 2026) put Zen 5 CPU cores, an RDNA iGPU and an XDNA 2 NPU on one automotive-grade chip, marketed directly at humanoid robots.

| | |
|---|---|
| Founded / HQ | 1969 · Santa Clara, CA |
| Architecture | x86 Zen 5 + XDNA 2 NPU (spatial AI Engine tiles, Xilinx heritage) + RDNA 3.5 iGPU; Versal adaptive SoCs |
| Edge flagship | Ryzen AI Embedded P100 / X100 |
| Software stack | Ryzen AI Software; Vitis AI (Versal); mainline Linux AMDXDNA driver |
| Primary market | Humanoids, industrial automation, automotive cockpits |
| Main advantage | x86 + NPU + GPU in one part with automotive grades and a Xen hypervisor for mixed-criticality software |

## History
AMD entered embedded AI through its 2022 acquisition of Xilinx (Versal, Vitis AI). At CES 2026 (Jan 5-7) it launched the Ryzen AI Embedded P100 and X100 processors for edge AI, targeting cockpits, industrial automation and humanoid robotics ([AMD press release](https://amd.com/en/newsroom/press-releases/2026-1-5-amd-introduces-ryzen-ai-embedded-processor-portfol.html); [CNX Software, Jan 7, 2026](https://www.cnx-software.com/2026/01/07/amd-launches-ryzen-ai-embedded-p100-and-x100-processors-with-up-to-50-tops-of-ai-performance/)).

## Architecture
The XDNA 2 NPU is a spatial array of AI Engine tiles inherited from Xilinx. This guide files it under heterogeneous NPU SoC, with the note that its engine is a spatial dataflow tile array rather than a single matrix unit. The Xen hypervisor lets a Linux HMI and a FreeRTOS control loop share one chip.

## Flagship products (vendor-claimed)
| Product | AI perf | Precision | CPU / GPU | Power | Status |
|---|---|---|---|---|---|
| Ryzen AI Embedded P100 (4-6 core) | 30 or 50 NPU TOPS | precision not stated | 4 or 6 Zen 5 cores; RDNA 3.5 iGPU | 15-54 W TDP (nominal 28 W) | launched Jan 2026; commercial/industrial/AEC-Q100 grades; up to 10-yr longevity |
| Ryzen AI Embedded P100 (8-12 core) | up to 80 "system" TOPS (CPU+GPU+NPU) | precision not stated | 8-12 Zen 5 cores | n/a | production shipments expected Jul 2026 ([AMD blog](https://amd.com/en/blogs/2026/amd-expands-ryzen-ai-embedded-p100-for-edge-ai.html)); not confirmed reached |
| Ryzen AI Embedded X100 | up to 50 NPU TOPS | precision not stated | up to 16 Zen 5 cores ("Strix Halo"-class); up to 40 GPU compute units | 55 W TDP ([CNX Software](https://www.cnx-software.com/2026/07/24/amd-launches-ryzen-ai-embedded-x100-processors-kria-ai-som-and-physical-ai-robotics-developer-platform/)); AMD lists 85 W for the X199 in its developer kit | on sale in the $5,499 [Kria AI Robotics Developer Platform](https://www.amd.com/en/products/system-on-modules/kria/ai/robotics-developer-platform.html), 28-week lead time (Dec 2026); first details from [Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/amds-new-x100-chip-lineup-puts-strix-halo-into-robots-apus-for-physical-ai-bring-zen-5-cpu-rdna-3-5-gpu-cores-to-compete-with-intels-panther-lake) |
| Versal AI Edge Gen 2 | not found | n/a | adaptive SoC | n/a | single-device pre-processing + inference ([The Robot Report](https://www.therobotreport.com/amd-releases-versal-gen-2-to-support-ai-edge-processing/)) |

## Software stack
Ryzen AI Software for the XDNA NPU and Vitis AI for Versal. The AMDXDNA accelerator driver is in mainline Linux, and Phoronix reported in Mar 2026 that Ryzen AI NPUs had become usable for LLMs under Linux ([LXer/Phoronix](https://lxer.com/module/newswire/view/362929/index.html)).

## Latest news (2026)
- Dec 2026: the Kria AI Robotics Developer Platform (X199, 128 GB) is listed at $5,499, the same as NVIDIA's AGX Thor kit. *([AMD](https://www.amd.com/en/products/system-on-modules/kria/ai/robotics-developer-platform.html).)*
- Jan 5-7, 2026 (CES): Ryzen AI Embedded P100 and X100 launched. *([CNX Software](https://www.cnx-software.com/2026/01/07/amd-launches-ryzen-ai-embedded-p100-and-x100-processors-with-up-to-50-tops-of-ai-performance/).)*
- 2026: P100 expanded to 8-12 cores (up to 80 system TOPS, vendor). *([AMD blog](https://amd.com/en/blogs/2026/amd-expands-ryzen-ai-embedded-p100-for-edge-ai.html).)*
- Mar 2026: Linux NPU support matures for LLM workloads. *([LXer/Phoronix](https://lxer.com/module/newswire/view/362929/index.html).)*

Caveat: NPU TOPS precision is not stated in the sources reviewed, and "system TOPS" sums CPU, GPU and NPU. The one full-robot comparison found was a collaboration with AMD; see [alternatives to Jetson](../hardware-comparison/README.md#alternatives-to-jetson).
