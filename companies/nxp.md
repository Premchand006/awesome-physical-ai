# NXP Semiconductors — eIQ (i.MX NPU SoC + Ara discrete NPU)

> The industrial-embedded incumbent. NXP's i.MX application processors already sit inside factory, automotive and robotics designs; with the **Kinara acquisition (closed Oct 2025)** it added a discrete **Ara** NPU for generative-AI offload next to those hosts.

| | |
|---|---|
| **Founded / HQ** | 2006 (spun out of Philips) · Eindhoven, Netherlands |
| **Architecture** | Heterogeneous **i.MX SoC** (integrated eIQ Neutron NPU) + discrete **Ara** dataflow-style NPU (ex-Kinara) |
| **Edge flagship** | i.MX 95 + **Ara240** (ex-Ara-2) DNPU |
| **Software stack** | **eIQ** (Neutron NPU tooling; the Ara SDK is being folded in) |
| **Primary market** | Industrial, robotics, automotive |
| **Strategic edge** | Incumbent MCU/MPU footprint and long-life supply, plus discrete GenAI offload |

## History
NXP completed its acquisitions of **Kinara** and Aviva Links on **Oct 28, 2025**; the Kinara deal was valued at **$307M in cash** before closing adjustments ([NXP newsroom](https://www.nxp.com/company/about-nxp/newsroom/NW-NXP-COMPLETES-ACQUISITIONS-AVIVA-LINKS-KINARA); [DatacenterDynamics](https://datacenterdynamics.com/en/news/nxp-semiconductors-acquires-ai-chip-startup-kinara-for-307m)). On **Jul 31, 2026** the Financial Times reported NXP was in talks to buy [Ambarella](ambarella.md) for ~$3.3B; no agreement had been announced as of Nov 30, 2026 ([Bits&Chips](https://bits-chips.com/article/nxp-explores-acquisition-of-us-edge-ai-firm-ambarella/)).

## Architecture
NXP pairs a general-purpose **i.MX** host (Arm cores, ISP, real-time domains, with a small integrated **eIQ Neutron NPU**) with an optional **Ara** discrete NPU over PCIe/M.2 for heavier vision and LLM workloads ([NXP blog](https://www.nxp.com/company/about-nxp/smarter-world-blog/BL-EDGE-AI-WITH-KINARA)). The host belongs in the heterogeneous-NPU-SoC family; the Ara co-processor is a dataflow-style accelerator.

## Flagship products (vendor-claimed)
| Product | AI perf | Precision | Memory | Power | Status |
|---|---|---|---|---|---|
| **Ara240 DNPU** (ex-Kinara **Ara-2**) | up to **40 eTOPS** | INT4 / INT8 / MSFP16 (NNP cores); RISC-V vector cores add INT16/INT32/FP16/FP32 | up to 16 GB LPDDR4 | **6–10 W typical, 2.5 W idle** (NXP datasheet Rev 4.1, Oct 16, 2026) | available; NXP Ara240 16 GB M.2 module listed Active (Oct 2026) |
| **Ara-1** | ~6 eTOPS | — | — | — | vision workloads |
| **i.MX 95** | NPU figure **conflicts**: 2 TOPS vs "up to 8 eTOPS" (FRDM i.MX 95 Pro board) | — | system LPDDR | SoC-level | available |

Sources: [NXP Ara240 datasheet, Rev 4.1, Oct 16, 2026](https://www.nxp.com/docs/en/data-sheet/ARA240COM.pdf); [NXP Ara SDK (data formats)](https://www.nxp.com/design/design-center/development-boards-and-designs/ara-software-development-kit:ARA-SDK); [NXP Ara240 16 GB M.2 module](https://www.nxp.com/design/design-center/development-boards-and-designs/ARA2-M2-16G-GT); [Hackster on Ara-2](https://www.hackster.io/news/kinara-s-ara-2-edge-ai-chip-is-up-to-eight-times-faster-can-run-large-language-models-on-device-1d875c39f781); [Hackster on Ara-1](https://www.hackster.io/news/nxp-goes-after-llms-at-the-edge-aquires-kinara-and-its-ara-40-tops-neural-processor-tech-38cd245f341d); [LinuxGizmos (FRDM i.MX 95 Pro)](https://linuxgizmos.com/nxp-frdm-i-mx-95-pro-pairs-six-cortex-a55-cores-with-8-etops-ai-acceleration/). Vendor LLM claim for Ara-2: 12 tok/s on Qwen1.5-7B (Kinara, Aug 8, 2024; [Business Wire](https://www.businesswire.com/news/home/20240808164943/en/Kinara-Ara-2-Processor-Hits-12-Tokens-Per-Second-Running-7-Billion-Parameter-LLMs)).

> **Naming note:** NXP now sells Kinara's Ara-2 as the **Ara240**; the Ara240 datasheet's ordering codes are the ARA-2120 parts ([NXP datasheet](https://www.nxp.com/docs/en/data-sheet/ARA240COM.pdf)). An earlier "<2 W typical" Ara-2 figure came from a Kinara-era fact sheet NXP no longer hosts, so this guide uses the current datasheet's 6–10 W. NXP's Ara240 fact sheet (Rev 2.0, Apr 2026) states 6.5 W typical ([NXP](https://www.nxp.com/docs/en/fact-sheet/ARA240DNPUFS.pdf)).

## Software stack
**eIQ** covers the integrated Neutron NPU; the Ara SDK is being folded into eIQ after the acquisition ([NXP blog](https://www.nxp.com/company/about-nxp/smarter-world-blog/BL-EDGE-AI-WITH-KINARA)).

## Latest news (2025–2026)
- **Oct 28, 2025:** completed the **Kinara** ($307M) and Aviva Links acquisitions. *([NXP newsroom](https://www.nxp.com/company/about-nxp/newsroom/NW-NXP-COMPLETES-ACQUISITIONS-AVIVA-LINKS-KINARA).)*
- **Jul 31, 2026:** FT-reported talks to acquire Ambarella (~$3.3B); no deal announced. *([Bits&Chips](https://bits-chips.com/article/nxp-explores-acquisition-of-us-edge-ai-firm-ambarella/).)*

**Caveat:** **eTOPS** is an "equivalent" marketing figure and is **not comparable to dense INT8 TOPS**. No independent hands-on benchmark of Ara-2 or the i.MX 95 NPU, and no MLPerf edge submission, was found as of Nov 2026.
