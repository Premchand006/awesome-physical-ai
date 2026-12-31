# Hardware comparison

Flagship specs side by side (reviewed 2026-11-30). Read the caveats first: every TOPS number is a peak vendor figure at the stated precision. INT4, INT8 and FP4 figures are not directly comparable, and neither are "eTOPS", "sparse TOPS" or "system TOPS". Independent third-party benchmarks are rare and are flagged where they exist. Shipping status and ownership now separate these parts more than headline TOPS do, so every curated table has a Status column.

Labels: "independent" means a third party ran a hands-on benchmark; "audited" means an audited result submitted by the vendor (e.g., MLPerf); "vendor" means the figure is the vendor's own claim.

## Edge accelerators: flagship parts
| Company | Flagship | AI perf (vendor) | Precision | On-chip / module memory | Power | Form factor | Status (Nov 2026) |
|---|---|---|---|---|---|---|---|
| [Hailo (Microchip)](../companies/hailo.md) | Hailo-10H | 40 / 20 TOPS | INT4 / INT8 | 4-8 GB on-module | ~2.5 W | M.2 | shipping; Microchip-owned since Sep 21, 2026 |
| [Hailo (Microchip)](../companies/hailo.md) | Hailo-8 | 26 TOPS | INT8 | on-chip (no DRAM) | ~2.5 W | M.2 / module | shipping |
| [SiMa.ai](../companies/sima-ai.md) | Modalix M-series | 50 TOPS | BF16 + INT8/16 | 8 or 32 GB on the module | <10 W | SoM / SoC | shipping |
| [Axelera](../companies/axelera.md) | Metis | up to 214 / 856 TOPS | INT8 | n/a | card-level | M.2 / PCIe | shipping |
| [Axelera](../companies/axelera.md) | Europa | 629 TOPS per AIPU | INT8 | 64 GB per AIPU + 128 MB L2 SRAM | 45 W TDP per AIPU | PCIe (Edge 232p) / 4-AIPU server card | shipping since Sep 15, 2026 ([StorageReview](https://www.storagereview.com/news/axelera-europa-ships-629-tops-at-45w-per-aipu-in-validated-dell-xe5-and-supermicro-servers)) |
| [Blaize](../companies/blaize.md) | GSP El Cano | 16 TOPS | INT8 | n/a | 7 W | module | listed; company under DOJ/SEC inquiry (Oct 2026 8-K) |
| [DeepX](../companies/deepx.md) | DX-M1 | 25 TOPS | INT8 | 4 GB LPDDR5 | 3-5 W | M.2 2280 | mass production (~Apr 2026) |
| [DeepX](../companies/deepx.md) | DX-M2 | not published | not published | n/a | ~5 W target | n/a | design complete Nov 2026; first silicon Mar 2027 |
| [MemryX](../companies/memryx.md) | MX3 (4-chip M.2) | 24 TOPS | 4/8/16-bit + BF16 | on-chip (~42M params) | 6-8 W | M.2 | shipping |
| [Mythic](../companies/mythic.md) | M1076 AMP | 25 TOPS | analog | up to 80M weights on-chip | 3 W | M.2 / PCIe | listed |
| [EnCharge](../companies/encharge.md) | EN100 (M.2) | 200+ TOPS | analog (charge); precision not stated by vendor | 32 GB LPDDR | 8.25 W | M.2 | early access; no GA found |
| [EnCharge](../companies/encharge.md) | EN100 (PCIe) | ~1 PetaOPS | analog (charge); precision not stated by vendor | 128 GB LPDDR | ~40 W | PCIe (4 NPUs) | early access; no GA found |
| [Ambarella](../companies/ambarella.md) | N1-655 | 12× 1080p30 + VLM | mixed | n/a | <20 W | SoC | shipping |
| [Qualcomm](../companies/qualcomm.md) | Snapdragon (Hexagon) | varies | INT2-16, FP8/16 | system | mobile | SoC | shipping |
| [NXP](../companies/nxp.md) | Ara240 DNPU (ex-Kinara Ara-2) | 40 eTOPS | INT4 / INT8 / MSFP16 | up to 16 GB LPDDR4 | 6-10 W typ, 2.5 W idle (NXP datasheet, Oct 2026) | chip / M.2 2280 | available; NXP 16 GB M.2 module Active |
| [BrainChip](../companies/brainchip.md) | AKD1500 | ~0.8 TOPS (800 GOPS) | event-based; bit-width not stated | on-chip | <300 mW | M.2 2230 ($129) / PCIe ($149) | shipping (Jul-Sep 2026) |
| [Rockchip](../companies/rockchip.md) | RK1828 | 20 TOPS | INT8 | 5 GB 3D-stacked DRAM | not published | SO-DIMM / M.2 | B2B; dev kit $1,029 incl. RK3588 SoM |

## Embedded SoCs (NPU on the host processor)
All figures are vendor-claimed; none had an independent hands-on benchmark as of Nov 2026.

| Company | Flagship | AI perf (vendor) | Precision | Power | Status (Nov 2026) |
|---|---|---|---|---|---|
| [Texas Instruments](../companies/texas-instruments.md) | AM69A | 32 TOPS | precision not stated in source | SoC-level | available |
| [Texas Instruments](../companies/texas-instruments.md) | TDA54-Q1 (TDA5) | up to 400 TOPS/device (family 10-1,200) | precision not stated | >24 TOPS/W claimed | sampling to select automotive customers by end-2026 |
| [Renesas](../companies/renesas.md) | RZ/V2H | 8 dense / 80 sparse TOPS | INT8 | ~10 TOPS/W claimed (no watt figure) | available |
| [AMD](../companies/amd.md) | Ryzen AI Embedded P100 | 50 NPU TOPS (80 "system" on 8-12-core parts) | precision not stated | 15-54 W TDP | 4-6-core launched Jan 2026; 8-12-core shipments expected Jul 2026 |
| [Rockchip](../companies/rockchip.md) | RK3588 | 6 TOPS | INT8 | SoC-level | available |
| [MediaTek](../companies/mediatek.md) | Genio Pro | >50 TOPS (system-level) | precision not stated | n/a | production slated Q3 2026 (unconfirmed) |
| [Google Coral NPU](../companies/google-coral.md) | Synaptics Astra SL2610 | ≤1 TOPS | int8/16, FP16/BF16 | milliwatt-class | GA planned Q2 2026 (unconfirmed) |
| [Black Sesame](../companies/black-sesame.md) | SesameX Aura / Huashan A2000 | 70 / up to 1,000 TOPS | precision not stated | n/a | Aura deploying (vendor); A2000 unclear |

## Edge platforms (host + accelerator)
| Platform | AI perf (vendor) | Precision | Memory | Power | Price | Status (Nov 2026) |
|---|---|---|---|---|---|---|
| [NVIDIA](../companies/nvidia.md) Jetson AGX Thor | up to 2,070 TFLOPS (sparse) | FP4 | 128 GB | 40-130 W | $5,499 dev kit | shipping |
| [NVIDIA](../companies/nvidia.md) Jetson T4000 (module) | ~1,200 TFLOPS | FP4 | 64 GB | 40-70 W | $2,999 at 1k units | available (Jan 2026) |
| [NVIDIA](../companies/nvidia.md) Jetson T3000 (module) | 865 TFLOPS (sparse) | FP4 | 32 GB LPDDR5X | not confirmed | not announced | announced; ships Q1 2027 |
| [NVIDIA](../companies/nvidia.md) Jetson T2000 (module) | 400 TFLOPS (sparse) | FP4 | 16 GB | not specified | not announced | announced; ships Q1 2027 |
| [NVIDIA](../companies/nvidia.md) Jetson Orin Nano Super | 67 TOPS | INT8 (sparse) | 8 GB | 7-25 W | $399 | shipping |
| [NVIDIA](../companies/nvidia.md) Jetson Orin Nano 2 | 78 TOPS | precision not stated | 8 GB | ~9 W claimed (Super-level perf) | not announced | announced; H1 2027 |
| [Qualcomm](../companies/qualcomm.md) Dragonwing IQ10 reference design | 700 TOPS | precision not stated | n/a | not published | n/a | commercially available Sep 2026 |
| [Horizon / D-Robotics](../companies/horizon-robotics.md) RDK S100P | 128 TOPS | INT8-equivalent | 24 GB LPDDR5 | [25 W](https://archive.d-robotics.cc/downloads/hardware/rdk_s100/rdk_s100/S100_SIP_Typical_Scenario_Power_Consumption_V1P0_20251015-en.xlsx) (module only, normal use); board supply up to 150 W | $899 | available (China focus) |
| Raspberry Pi 5 + AI HAT+ 2 (Hailo-10H) | 40 TOPS | INT4 | 8 GB on HAT (LPDDR4X or LPDDR5; sources conflict) | ~2.5 W (NPU) | $200 + Pi ($130 at launch) | shipping |

Prices were checked on 2026-12-28 for Jetson and the AI HAT+ 2. NVIDIA raised Jetson prices in July 2026 ([CNX Software, Jul 22, 2026](https://www.cnx-software.com/2026/07/22/nvidia-increases-the-price-of-jetson-modules-and-devkits-by-up-to-101/); current list: [NVIDIA Jetson FAQ](https://developer.nvidia.com/embedded/faq)). The AI HAT+ 2 went up in April 2026 ([The Register](https://www.theregister.com/on-prem/2026/04/01/prices-hiked-on-most-raspberry-pi-4-and-5-variants/5222785)) and is listed at $200 by [PiShop.us](https://www.pishop.us/product/raspberry-pi-ai-hat-2).

Sources for the new 2026 rows: [CNX Software (T3000/T2000)](https://www.cnx-software.com/2026/07/16/nvidia-jetson-t2000-and-t3000-modules-for-edge-ai-and-robotics-applications/); [HPCwire (Orin Nano 2)](https://www.hpcwire.com/off-the-wire/nvidia-unveils-jetson-orin-nano-2-for-robotics-and-edge-ai/); [NVIDIA IR (T4000)](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Releases-New-Physical-AI-Models-as-Global-Partners-Unveil-Next-Generation-Robots/default.aspx); [HotHardware (IQ10)](https://hothardware.com/news/qualcomm-unveils-dragonwing-iq10); [CNX Software (RDK S100P)](https://www.cnx-software.com/?p=176441); [CNX Software (AI HAT+ 2)](https://www.cnx-software.com/2026/01/15/raspberry-pi-ai-hat-2-targets-generative-ai-llm-vlm-with-hailo-10h-accelerator/).

## Alternatives to Jetson
NVIDIA raised Jetson prices by up to 101% in July 2026, and people building ROS robots started [asking what else they could use](https://discourse.openrobotics.org/t/56841). The answer depends mostly on software. If your code needs CUDA, none of the boards below will run it without porting. Prices were checked on 2026-12-31 unless a date is given.

What Jetson costs now:

| Jetson | AI perf (vendor, sparse INT8) | Memory | Power | Before July 2026 | Now |
|---|---|---|---|---:|---:|
| Orin Nano Super dev kit | 67 TOPS | 8 GB | 7-25 W | $249 | $399 |
| Orin NX 16 GB module | 157 TOPS | 16 GB | 10-40 W | $599 | $999 at 1k units |
| AGX Orin 64 GB dev kit | 275 TOPS | 64 GB | 15-60 W | $1,999 | $3,499 |

Sources: [NVIDIA Jetson FAQ](https://developer.nvidia.com/embedded/faq) for current prices, [CNX Software](https://www.cnx-software.com/2026/07/22/nvidia-increases-the-price-of-jetson-modules-and-devkits-by-up-to-101/) for the old ones, and [NVIDIA](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) for the specs. The Orin NX module also needs a carrier board. AGX Thor and T4000 are in the table above.

What you could use instead:

| Board | AI perf (vendor) | Memory | Price | ROS 2 | Watch out for |
|---|---|---|---:|---|---|
| D-Robotics RDK X5 | 10 TOPS, precision not stated | 4 or 8 GB | [$130](https://www.dfrobot.com/product-2945.html) / [$190](https://www.dfrobot.com/product-2944.html) | sold for ROS robots | far less compute than any Orin; models must be converted for its BPU |
| Radxa ROCK 5B+ (RK3588) | 6 TOPS INT8 | 8 GB version | [$129.99, sold out in Apr 2026](https://www.cnx-software.com/2026/04/28/what-a-difference-two-years-make-comparing-sbc-prices-in-2024-and-2026/) | used by [people in the thread](https://discourse.openrobotics.org/t/56841) | the same thread warns about immature tools |
| AMD Kria KV260 | FPGA; no TOPS figure found | 4 GB | [$249](https://www.amd.com/en/products/system-on-modules/kria/k26/kv260-vision-starter-kit.html) | not stated on the product page | 26-week lead time; FPGA skills help |
| AMD Kria KR260 | FPGA; no TOPS figure found | 4 GB | [$349](https://www.amd.com/en/products/system-on-modules/kria/k26/kr260-robotics-starter-kit.html) | yes, native | same as the KV260 |
| Raspberry Pi 5 + AI HAT+ 2 | 40 TOPS INT4 (Hailo-10H) | 8 GB on the HAT, plus the Pi's own | $200 + Pi | not checked | an 8 GB Pi 5 was [$175 in Apr 2026](https://www.cnx-software.com/2026/04/28/what-a-difference-two-years-make-comparing-sbc-prices-in-2024-and-2026/), so the pair costs about as much as an Orin Nano Super |
| Arduino VENTUNO Q (Qualcomm IQ-8275) | 40 TOPS [INT8, dense](https://docs.qualcomm.com/doc/87-83839-1/87-83839-1_REV_A_Qualcomm_IQ8_Series_Product_Brief.pdf) | 16 GB | [$399](https://store-usa.arduino.cc/products/ventuno-q) | [yes](https://www.arduino.cc/product-ventuno-q/) | new in 2026; no independent benchmark found |
| D-Robotics RDK S100 | 80 TOPS INT8 | 12 GB | [$499](https://www.dfrobot.com/product-2945.html) | D-Robotics' own ROS-based stack | China-focused ecosystem |
| D-Robotics RDK S100P | 128 TOPS INT8-equivalent | 24 GB | [$899](https://www.dfrobot.com/product-2945.html) | [based on ROS 2 Humble](https://www.cnx-software.com/?p=176441) | China-focused ecosystem; no independent benchmark found |
| AMD Kria AI developer platform (Ryzen AI Embedded X199) | up to 50 TOPS on the NPU, precision not stated, plus a large GPU | 128 GB | [$5,499](https://www.amd.com/en/products/system-on-modules/kria/ai/robotics-developer-platform.html) | [yes](https://newsroom.amd.com/news/aai-2026-kria-robotics-dev-platform/) | same price as the AGX Thor kit; 28-week lead time |

These TOPS figures use different precisions and counting methods, so they do not rank the boards. Qualcomm's Dragonwing IQ10 also came up in the thread, but we found no public price.

How to narrow it down:

- You depend on CUDA, Isaac ROS or published robot-policy code: stay on Jetson. Try a faster runtime before you pay for a bigger board, because [software alone changed one policy's speed by about 13 times](../vla-and-world-models/on-device-benchmarks.md).
- You run object detection or tracking: an accelerator on a small computer is often enough. Hailo-8, DeepX DX-M1 and MemryX MX3 modules cost $139 to $169 and have [independent benchmarks](#which-edge-ai-accelerators-have-independent-benchmarks).
- You want ROS 2 on a small budget: the RDK X5 is the cheapest board here that is sold for it.
- You need more memory at the price of an Orin Nano Super: the VENTUNO Q has 16 GB against 8 GB, but little public testing.
- You need fixed timing or unusual sensors: Kria's FPGA suits that, with only 4 GB of memory.
- You run a full autonomy stack with a large model: compare AGX Thor with AMD's X100 series. It will not save money on the developer kit.

The [picker](../docs/picker/) includes the three Jetson boards, the AI HAT+ 2, RDK S100, RDK S100P and VENTUNO Q. We left out the others because we found no published power consumption, or no TOPS figure with its precision.

There is one public comparison on a full robot workload. Open Navigation, which maintains Nav2, ran a simulated warehouse forklift with nine sensor streams and a vision-language model:

| Platform, at maximum power | Mean CPU use | Missed control deadlines per second | Mean board power |
|---|---:|---:|---:|
| AMD Strix Halo (stand-in for the X100 series) | 18.1% | 0.46 | 118 W |
| Jetson AGX Thor | 49.8% | 1.58 | 92 W |
| Jetson AGX Orin | 93.6% | 5.65 | 31 W |

It found the AMD part and Thor very close on GPU and memory, with AMD ahead on CPU. AGX Orin did not finish 70% of its missions, so its power figure covers less work. The work was [a collaboration with AMD](https://opennav.org/news/opennav-robotics-workload-benchmark/), which Open Navigation says did not influence it. The [method, logs and code](https://open-navigation.github.io/opennav_robotics_workload_benchmark/) are public.

Using something that is not listed, or seeing a different price? [Tell us](https://github.com/Premchand006/awesome-physical-ai/issues/new?template=correction.yml).

## Datacenter context
| Company | Part | Notes | Status (Nov 2026) |
|---|---|---|---|
| [Groq](../companies/datacenter-context.md) | LPU | ~230 MB SRAM/chip, no HBM; >1,600 tok/s vendor / ~241 tok/s independent (Llama-2-70B) | neocloud service, not a purchasable part; LPU IP licensed to NVIDIA |
| [Tenstorrent](../companies/datacenter-context.md) | Blackhole p100a / Galaxy Blackhole | open-source bare-metal kernels; p100a from $999 ([Inside Deep Tech](https://www.insidedeeptech.com/tenstorrent-blackhole-tensix-risc-v-jim-keller-full-guide/)) | Galaxy Blackhole GA Apr 28, 2026 |
| [Axelera](../companies/axelera.md) | Europa 4-AIPU server card | 4 × 629 INT8 TOPS (vendor); validated in Dell XE5 and Supermicro 111AD | shipping since Sep 15, 2026 |
| [Qualcomm](../companies/qualcomm.md) | AI200 (2026) / AI250 (2027) | 768 GB LPDDR/card; 160 kW racks | AI200 shipment not re-verified |

## All tracked parts (auto-generated)

The curated tables above are the human-readable view. The table below is generated from
[`data/hardware.yaml`](../data/hardware.yaml) by [`scripts/generate_tables.py`](https://github.com/Premchand006/awesome-physical-ai/blob/main/scripts/generate_tables.py).
The YAML file is the single machine-readable source of truth and also feeds the [interactive picker](../docs/picker/).
Edit the YAML, not this block. Parts enter the YAML only when both a power figure and a stated precision are published, so several 2026 parts appear only in the curated tables above.

<!-- HW-TABLE:START -->
<!-- AUTO-GENERATED from data/hardware.yaml by scripts/generate_tables.py. Do not edit by hand. -->

| Part | Vendor | AI perf (peak) | Power | Memory | GenAI | Price | Status | Src |
|---|---|---|---|---|---|---|---|---|
| NVIDIA Jetson AGX Thor (Dev Kit) | NVIDIA | 2070 TFLOPS (FP4) | 40-130 W | 128 GB LPDDR5X | yes | $5,499 | available | vendor |
| NVIDIA Jetson Orin Nano Super (Dev Kit) | NVIDIA | 67 TOPS (INT8-sparse) | 7-25 W | 8 GB LPDDR5, 102 GB/s | yes | $399 | available | vendor |
| NVIDIA Jetson AGX Orin 64 GB (Dev Kit) | NVIDIA | 275 TOPS (INT8-sparse) | 15-60 W | 64 GB LPDDR5, 204.8 GB/s | yes | $3,499 | available | vendor |
| NVIDIA Jetson Orin NX 16 GB (module) | NVIDIA | 157 TOPS (INT8-sparse) | 10-40 W | 16 GB LPDDR5 | yes | $999 (1k units; needs a carrier board) | available | vendor |
| D-Robotics RDK S100 (Dev Kit) | D-Robotics | 80 TOPS (INT8-equivalent) | 20 W (module only, normal use) | 12 GB LPDDR5 | yes | $499 | available | vendor |
| D-Robotics RDK S100P (Dev Kit) | D-Robotics | 128 TOPS (INT8-equivalent) | 25 W (module only, normal use) | 24 GB LPDDR5 | yes | $899 | available | vendor |
| Arduino VENTUNO Q (Qualcomm IQ-8275) | Arduino | 40 TOPS (INT8) | 7-37 W (whole board; max is a peak) | 16 GB LPDDR5 | yes | $399 | available | vendor |
| NVIDIA Jetson T4000 (module) | NVIDIA | 1200 TFLOPS (FP4) | 40-70 W | 64 GB | yes | $2,999 (1k units) | available | vendor |
| Raspberry Pi 5 + AI HAT+ 2 (Hailo-10H) | Raspberry Pi | 40 TOPS (INT4) | 2-3 W | 8 GB on HAT (LPDDR4X or LPDDR5; sources conflict) + Pi RAM | yes | $200 (HAT only) | available | independent |
| Hailo-10H (discrete M.2) | Hailo (Microchip) | 40 TOPS (INT4) | 2-3 W | 4-8 GB on-module LPDDR4X | yes | $229 (8 GB) | available | independent |
| Hailo-8 (discrete M.2) | Hailo (Microchip) | 26 TOPS (INT8) | 2-3 W | on-chip (no external DRAM) | no | $169 | available | independent |
| SiMa.ai Modalix (MLSoC) | SiMa.ai | 50 TOPS (BF16+INT8/16) | 5-10 W | 8-32 GB LPDDR5 on module | yes | $349 (8 GB SoM, 1k units) | available | vendor |
| Axelera Metis (M.2 / PCIe) | Axelera | 214 TOPS (INT8) | 8-40 W | on-card | no | from €264.95 (M.2) or €348.95 (PCIe) | available | independent |
| Axelera Europa (PCIe) | Axelera | 629 TOPS (INT8) | 45 W | 64 GB per AIPU + 128 MB on-chip L2 SRAM | yes | n/a | available | vendor |
| Blaize GSP (El Cano) | Blaize | 16 TOPS (INT8) | 7 W | on-module | no | n/a | available | vendor |
| DeepX DX-M1 | DeepX | 25 TOPS (INT8) | 3-5 W | 4 GB LPDDR5 | no | $139 | available | independent |
| MemryX MX3 (4-chip M.2) | MemryX | 24 TOPS (4/8/16-bit+BF16) | 6-8 W | on-chip (~42M params, no external DRAM) | no | $149 | available | independent |
| Mythic M1076 AMP (analog) | Mythic | 25 TOPS (analog) | 3 W | up to 80M weights on-chip | no | n/a | available | vendor |
| EnCharge EN100 (M.2) | EnCharge | 200 TOPS (analog-charge; bit-precision not stated by vendor) | 8-9 W | 32 GB LPDDR (up to 68 GB/s) | yes | n/a | samples | vendor |
| EnCharge EN100 (PCIe, 4 NPUs) | EnCharge | 1 PetaOPS (analog-charge; bit-precision not stated by vendor) | 40 W | 128 GB LPDDR (272 GB/s total) | yes | n/a | samples | vendor |
| Ambarella N1-655 (CVflow SoC) | Ambarella | 12 streams (VLM-mixed) | 15-20 W | system | yes | n/a | available | vendor |

> Src: "independent" means a third party benchmarked the part; "vendor" means the figure is the vendor's own claim. AI perf is a peak figure at the stated precision, and INT4, INT8 and FP4 are not comparable. `samples` means announced or sampling, not generally shipping.
<!-- HW-TABLE:END -->

## Common questions
### Can you compare TOPS figures between edge-AI chips?
Only at the same precision. TOPS counts peak operations per second, and the same chip scores higher at lower precision: Hailo-10H is rated 40 TOPS at INT4 and 20 TOPS at INT8. Jetson AGX Thor's 2,070 TFLOPS is a sparse FP4 figure, so it cannot be set against an INT8 number from another vendor.

### Which edge-AI accelerators have independent benchmarks?
As of Nov 2026: MemryX MX3, Hailo-8, Hailo-10H, Axelera Metis and DeepX DX-M1. Figures for the other edge parts on this page are vendor claims, apart from the audited but NVIDIA-submitted MLPerf v6.1 result for Jetson AGX Thor.

### Which edge-AI accelerators can run LLMs?
Parts with their own DRAM: the Jetson modules, Hailo-10H, Axelera Europa, SiMa.ai Modalix, EnCharge EN100 (early access), NXP Ara240 and Rockchip RK1828. Hailo-8, MemryX MX3 and Mythic M1076 keep weights on-chip, which suits vision models and leaves too little room for large language models.

### What is the difference between Hailo-8 and Hailo-10H?
Hailo-8 is a 26 TOPS (INT8) vision accelerator with no external DRAM. Hailo-10H is rated 20 TOPS at INT8 and 40 TOPS at INT4, and carries 4-8 GB of memory on the module so it can run generative models. Both draw about 2.5 W.

## How to read efficiency claims
- TOPS/W is the fairest comparison for edge parts, but it's still a peak figure. Hailo-10H ≈ 16 TOPS/W; Blaize ≈ >10 TOPS/W; Mythic claims 120 TOPS/W (next-gen, unverified). Axelera Metis's claimed ≈ 15 TOPS/W should be read next to the one hobbyist measurement: ~270 FPS/W on ResNet-50 against 614 FPS/W claimed, with ~2,050 FPS against 3,200 FPS marketed (Mario Bergeron, [Hackster "Edge AI Power 4"](https://www.hackster.io/AlbertaBeef/edge-ai-power-4-measuring-the-power-of-axelera-metis-84e63f); numbers via search summaries because the page blocked automated fetches).
- Independent data points today: MemryX (Phoronix / Anton Maltsev hands-on), Hailo-10H (CNX Software), Hailo-8 (widely third-party benchmarked), Axelera Metis (Hackster Edge AI Power series, above), DeepX DX-M1 (Hackster Edge AI Power series), Groq (~241 tok/s Llama-2-70B). Everything else is vendor-sourced.
- Audited, vendor-submitted: MLPerf Inference is the only audited cross-vendor benchmark, but edge participation is thin. v6.0 (Apr 1, 2026) added a YOLOv11-Large edge object-detection test ([MLCommons via GlobeNewswire](https://www.globenewswire.com/news-release/2026/04/01/3266801/0/en/mlcommons-releases-new-mlperf-inference-v6-0-benchmark-results.html)). v6.1 (Sep 16, 2026) drew a record 30 submitters and added an Edge Agentic LLM benchmark ([HPCwire](https://www.hpcwire.com/off-the-wire/mlcommons-sets-participation-record-with-new-mlperf-inference-v6-1-benchmark-results/)). On it, Jetson AGX Thor posted 52.33 output tok/s, 247 ms median TTFT and 87.94% BFCL accuracy on Qwen3.6-27B (NVFP4), finishing the workload in 24 min 36 s versus 2 h 37 min for a llama.cpp reference run on the same hardware, a 6.4× gap from software alone ([NVIDIA Technical Blog](https://developer.nvidia.com/blog/tensorrt-edge-llm-completes-the-mlperf-edge-agentic-benchmark-6-4x-faster-on-jetson-agx-thor/)).
- The gaps are informative: no MLPerf edge submissions from Hailo, DeepX, Axelera, MemryX, SiMa.ai or EnCharge, or from the embedded incumbents, were found for v6.0/v6.1. (The raw v6.0 result CSVs were not filtered by submitter, so a small submission could have been missed: [results repo](https://github.com/mlcommons/inference_results_v6.0).)
- Commercially run, not neutral: Au-Zone's EdgeFirst Perception Index (EFPI, Q2 2026) measured full-pipeline YOLO throughput (e.g., 260 YOLOv8n FPS on Jetson Orin Nano Super), but Au-Zone is a commercial vendor running its own tooling with vendor contributors ([Edge AI & Vision Alliance, Jul 2026](https://www.edge-ai-vision.com/2026/07/beyond-tops-the-first-full-pipeline-ai-vision-benchmark/)). Partner tests (Radxa) likewise found no CNN-vision gain from Rockchip's RK1828 over the RK3588 ([CNX Software](https://www.cnx-software.com/2025/12/30/rockchip-rk1820-rk1828-so-dimm-and-m-2-llm-vlm-ai-accelerator-modules-devkits-and-benchmarks/)).
- Memory caps model size. Parts with no external DRAM (Hailo-8, MemryX, Mythic) are very good for vision but limited for large LLMs; parts with on-module LPDDR (Hailo-10H, EnCharge, Jetson, Europa, Ara-2) or stacked DRAM (RK182x) can host generative models.

Full per-company detail: [companies](../companies/README.md). The models these run: [vla-and-world-models](../vla-and-world-models/README.md).
