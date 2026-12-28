# Hailo (Microchip): Hailo AI Software Suite (structural dataflow NPU)

> Hailo, now Microchip Technology's edge-AI line, makes some of the most power-efficient edge vision accelerators. It maps each network layer to physical nodes on the chip so data flows like an assembly line, avoiding a GPU's memory traffic. Its chips are in the Raspberry Pi AI HAT+ and AI HAT+ 2.

| | |
|---|---|
| Founded / HQ | 2017 · Tel Aviv, Israel (Orr Danon, Avi Baum) · a Microchip Technology business since Sep 21, 2026 (price undisclosed; [Microchip](https://ir.microchip.com/news-events/press-releases/detail/1415/microchip-technology-completes-acquisition-of-hailo)) |
| Architecture | Hardwired structural dataflow NPU |
| Edge flagship | Hailo-10H (GenAI-capable) |
| Software stack | Hailo AI Software Suite (HailoRT, TAPPAS, Dataflow Compiler, Model Zoo) |
| Primary market | Smart cameras, automotive, retail, smart cities, Raspberry Pi developers |
| Main advantage | High performance per watt for vision; mature tools; 100+ customers and 10,000+ developers (per Microchip, Sep 2026) |

## History
Founded in 2017, Hailo became one of the most widely used independent edge-AI accelerators, in part by powering Raspberry Pi's AI accessories. It raised more than $340M; the April 2, 2024 $120M Series C extension lifted its valuation to ~$1.2B.

In 2026 Hailo went from cutbacks to a sale. In Jan 2026 Hailo cut ~10% of staff to refocus on robotics and Physical AI ([Calcalist](https://www.calcalistech.com/ctechnews/article/hyzk11etvwx)). By Apr 3, 2026 its valuation was reported below $500M amid a non-binding SPAC MOU, per Delek Automotive's filings ([Calcalist](https://www.calcalistech.com/ctechnews/article/rj000qzaowx)). Microchip announced the acquisition on Jul 24, 2026 and closed it on Sep 21, 2026, at an undisclosed price ([EE Times, Jul 28, 2026](https://www.eetimes.com/microchip-acquires-edge-ai-chip-startup-hailo/); [Morningstar/GlobeNewswire, Sep 2026](https://www.morningstar.com/news/globe-newswire/9830195/microchip-technology-completes-acquisition-of-hailo)).

## Architecture
Hailo's structural dataflow design compiles a neural network directly onto the silicon's compute/memory fabric. Because intermediate activations stay on-chip and stream between layers, Hailo avoids the constant DRAM round-trips of a GPU, which is where its efficiency comes from (Hailo-10H: ~16 TOPS/W). The trade-off: custom (non-Model-Zoo) models must be compiled and quantized through the Dataflow Compiler.

## Flagship products (verified)
| Product | AI perf | Precision | Memory | Power | Notes |
|---|---|---|---|---|---|
| Hailo-8 | 26 TOPS | INT8 | on-chip (no DRAM) | ~2.5 W | mature CV workhorse |
| Hailo-8L | 13 TOPS | INT8 | on-chip | low | entry level |
| Hailo-10H | 40 / 20 TOPS | INT4 / INT8 | 4/8 GB on-module | ~2.5 W typ | GenAI; GA Jul 22, 2025; AEC-Q100 G2 |

The Hailo-10H powers the Raspberry Pi AI HAT+ 2 (launched Jan 15, 2026). It launched at $130 ([CNX Software](https://www.cnx-software.com/2026/01/15/raspberry-pi-ai-hat-2-targets-generative-ai-llm-vlm-with-hailo-10h-accelerator/)) and was listed at $200 by [PiShop.us](https://www.pishop.us/product/raspberry-pi-ai-hat-2) on 2026-12-28. Bare Hailo-8 M.2 modules were $169 at [Electromaker](https://www.electromaker.io/blog/article/hailo-8-vs-hailo-8l-vs-hailo-10h-which-ai-accelerator-should-you-buy). Sources conflict on the on-board memory type (LPDDR4X per [Heise](https://heise.de/-11136612); LPDDR5 per Jeff Geerling's PCIe device database).

## Software stack
Hailo AI Software Suite: HailoRT (runtime), TAPPAS (GStreamer pipelines), Hailo Dataflow Compiler, Hailo Model Zoo; integrates TF/PyTorch/ONNX/Keras on x86/ARM hosts. Suite: [hailo.ai/products/hailo-software/hailo-ai-software-suite](https://hailo.ai/products/hailo-software/hailo-ai-software-suite/) · GitHub: [github.com/hailo-ai](https://github.com/hailo-ai). No Suite release notes dated Jun-Nov 2026 were found in the 2026-11-30 review.

## News (2025-2026)
- Jul 22, 2025: general availability of the Hailo-10H with on-device generative AI. *(Hailo newsroom.)*
- Jan 15, 2026: Raspberry Pi AI HAT+ 2 (Hailo-10H) launched.
- Jan 2026: laid off ~10% of staff to refocus on robotics and Physical AI. *([Calcalist](https://www.calcalistech.com/ctechnews/article/hyzk11etvwx).)*
- Apr 3, 2026: Calcalist, citing Delek Automotive's financial statements, reported Hailo's valuation had fallen from the ~$1.2B peak to under $500M while it pursued a SPAC merger (non-binding MOU signed Mar 2026). *([Calcalist](https://www.calcalistech.com/ctechnews/article/rj000qzaowx).)*
- Jul 24, 2026: Microchip Technology agreed to acquire Hailo. EE Times reported that ~80% of Hailo's developer community works on Raspberry Pi hardware. *([EE Times](https://www.eetimes.com/microchip-acquires-edge-ai-chip-startup-hailo/).)*
- Sep 21, 2026: acquisition closed (price undisclosed). Microchip said it "plans to continue supporting Hailo's existing product portfolio, software environment and customer engagements." *([Microchip](https://ir.microchip.com/news-events/press-releases/detail/1415/microchip-technology-completes-acquisition-of-hailo).)*
- Integrations with HP (M.2 AI Accelerator card) and Fujitsu.

Ownership caveat: product continuity is *stated by Microchip*, not guaranteed. The post-acquisition roadmap (Hailo-10H successors) and the terms of the Raspberry Pi partnership had not been publicly stated as of Nov 2026. Analysts note that software investment will decide whether the line thrives ([Jon Peddie Research](https://www.jonpeddie.com/news/microchip-acquires-edge-ai-leader-hailo/)).

> Independent note: CNX Software's hands-on with the AI HAT+ 2 found the Raspberry Pi 5 CPU sometimes *matched* the Hailo-10H on raw LLM token generation; the accelerator's real win is offloading (total system power ~7.2-7.6 W with Hailo vs ~10.2-10.6 W CPU-only). Vendor figures cite first-token <1 s and ~10 tokens/s on 2B-param LLMs.
