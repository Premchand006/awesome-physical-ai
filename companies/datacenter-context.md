# Datacenter Context — Groq & Tenstorrent

These two aren't edge-device companies, but they define the *other* end of the Physical-AI compute spectrum (training and large-model inference) and illustrate two more architecture philosophies. We include them for context in the [landscape comparison](README.md).

## Groq — deterministic LPU (now an inference cloud)
| | |
|---|---|
| **Founded / HQ** | 2016 · Mountain View, CA (founded by Jonathan Ross, creator of Google's first TPU). Ross joined NVIDIA in late 2025; Groq is now led by **executive chairman Alex Davis** ([Bloomberg, Nov 6, 2026](https://www.bloomberg.com/news/articles/2026-11-06/neocloud-groq-aims-to-double-value-to-8-billion-amid-ai-selloff)) |
| **Architecture** | **Deterministic Language Processing Unit (LPU)** |
| **Software** | GroqCompiler / GroqWare |
| **Edge** | Now an **inference-cloud ("neocloud") operator**; LPU IP licensed to NVIDIA |

Groq's LPU has **no branch predictors, caches, or out-of-order logic** — the **GroqCompiler plans every byte's movement at compile time**, before the chip runs. The original chip carries ~230 MB of on-chip SRAM at ~80 TB/s and **no HBM**, so a large model must be **sharded across hundreds of chained cards**. The payoff is extreme, predictable streaming throughput (vendor figures >1,600 tokens/s on some models; an independent benchmark of ~241 tokens/s on Llama-2-70B).

**The NVIDIA deal (contested framing):** NVIDIA announced a deal on **Dec 24, 2025** widely described as a **non-exclusive license to Groq's LPU architecture plus an acqui-hire** of Jonathan Ross and most engineers; the product was rebranded **"NVIDIA Groq 3 LPX"** for the Vera Rubin platform (shipment not re-verified as of Nov 2026). The price is reported as **~$17B** (Reuters/NYT) to **~$20B** (other outlets). U.S. Senators opened an antitrust inquiry (~March 2026) over the "reverse acqui-hire" structure, and the **DOJ opened a formal probe (reported Sep 9, 2026)**; officials reportedly do not expect the deal to be unwound ([The Star/Reuters](https://www.thestar.com.my/tech/tech-news/2026/09/10/us-doj-probes-nvidia039s-licensing-deal-with-ai-startup-groq-nyt-reports); [The Next Web](https://thenextweb.com/news/doj-nvidia-groq-licensing-antitrust-review)). In **Oct 2026** former shareholders sued Groq's ex-board in Delaware Chancery; NVIDIA is not a defendant ([Bloomberg Law](https://news.bloomberglaw.com/esg/nvidias-20-billion-groq-deal-draws-investor-court-challenge); [Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/former-groq-engineers-sue-board-over-usd20-billion-nvidia-deal-saying-it-handed-nvidia-the-lpu-and-the-team-that-built-it-plaintiffs-allege-the-board-kept-billions-from-other-shareholders)). *Some outlets call it an acquisition; others dispute that — do not assert "NVIDIA acquired Groq" without the qualifier.*

**Groq after the deal:** Groq Inc. still exists, but Bloomberg describes it as "formerly a chipmaker" that now sells inference compute as a data-center operator. It was valued at **$3.15B in Aug 2026** (excluding a $350M raise) and is seeking a round at **$8B** (Nov 2026) ([Bloomberg](https://www.bloomberg.com/news/articles/2026-11-06/neocloud-groq-aims-to-double-value-to-8-billion-amid-ai-selloff)).

## Tenstorrent — RISC-V Tensix grid
| | |
|---|---|
| **Founded / HQ** | 2016 · Toronto, Canada (led by Jim Keller) |
| **Architecture** | **Tensix core grid (RISC-V + matrix/vector engines)** |
| **Software** | **TT-Metalium** (low-level) / TT-Buda (high-level; whether TT-Buda has been superseded by TT-Forge was not re-verified in Nov 2026) |
| **Edge** | Fully open-source, bare-metal kernel programming |

Each **Tensix** core combines RISC-V cores with matrix/vector engines and a hardware packer/unpacker for format conversion. Unlike Groq's fixed deterministic pipeline, Tenstorrent exposes a **programmable, general grid** — and its **bare-metal kernels are fully open source**, positioning it as the open alternative for developers who want low-level control without NVIDIA's licensing model.

**Latest news (2026):**
- **Apr 28, 2026:** Galaxy Blackhole reached general availability; Blackhole **p100a** cards start at **$999**. *([Inside Deep Tech](https://www.insidedeeptech.com/tenstorrent-blackhole-tensix-risc-v-jim-keller-full-guide/).)*
- **Jun 2026 (reported, secondary source):** Qualcomm was reported to be in talks to acquire Tenstorrent at $8–10B; no deal followed. *([Revenue Memo](https://www.revenuememo.com/p/tenstorrent-funding), summarizing The Information.)*
- **Oct 19, 2026:** **Series E at a $6.2B post-money valuation**, led by Trace Capital and Innovation X. **The amount conflicts across sources:** SiliconANGLE reports **$1.5B**; other coverage cites **~$1.29B** based on an Aug 2026 SEC filing. *([SiliconANGLE](https://siliconangle.com/2026/10/19/chip-legend-jim-kellers-tenstorrent-raises-1-5b-to-expand-its-open-compute-ecosystem/); [Revenue Memo](https://www.revenuememo.com/p/tenstorrent-funding).)*

## Why they matter for Physical AI
Robots are trained in the cloud before they're deployed at the edge. Groq (fast inference, now sold as a cloud service) and Tenstorrent (open training/inference hardware) represent the "train and serve large models" tier that feeds the foundation models and VLA policies which ultimately run on edge silicon like Jetson, Hailo, or SiMa.ai. See [../vla-and-world-models/README.md](../vla-and-world-models/README.md).
