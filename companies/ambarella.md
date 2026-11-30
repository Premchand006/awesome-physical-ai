# Ambarella — CVflow (edge-vision SoC)

> The video-plus-AI specialist. Ambarella combines high-quality video processing with on-chip AI (CVflow), powering security cameras, cars, and robots — and has been the subject of reported acquisition talks (no deal announced as of Nov 30, 2026).

| | |
|---|---|
| **Founded / HQ** | 2004 · Santa Clara, CA (NASDAQ: AMBA; Fermi Wang) |
| **Architecture** | **CVflow** NPU integrated in a vision SoC |
| **Edge flagship** | N1 / CV5 / CV7 series (N1-655) |
| **Software stack** | CVflow toolkit (**Cooper** dev platform) |
| **Primary market** | Security cameras, automotive, AMRs |
| **Strategic edge** | Tight video + AI integration at very low power |

## History
A long-time video-SoC company (IPO 2012), Ambarella pivoted to edge AI with **CVflow**. It reported **30M+ cumulative edge-AI SoCs (March 2025)** and an installed base of **55M+ AI SoC units (Nov 24, 2026)** ([SEC 8-K Ex. 99.1](https://www.sec.gov/Archives/edgar/data/0001280263/000119312526475716/d912526dex991.htm)). In 2025 it was reported to be exploring strategic options including a sale, and in Jul 2026 the FT reported talks with NXP (see below).

## Architecture
**CVflow** is a vision-optimized NPU embedded alongside Ambarella's image pipeline, so a single SoC handles multi-stream video decode *and* AI inference. **CVflow 3.0** supports generative models from 0.5–34B parameters.

## Flagship products (verified)
| Product | Capability | Power | Notes |
|---|---|---|---|
| **N1-655** | 12× simultaneous 1080p30 decode + multimodal VLM + CNN | <20 W | runs Phi / Gemma / LLaVA-OneVision / Llama |
| **CV5 / CV7** | edge vision SoCs | low | security/automotive |

No new SoC announcement dated Jun–Nov 2026 was found in the 2026-11-30 review.

## Software stack
CVflow toolchain and the **Cooper** developer platform. Company/docs: [ambarella.com](https://www.ambarella.com/).

## Latest news (2025–2026)
- **Jan 7, 2025 (CES):** **N1-655** — on-chip decode of 12 simultaneous 1080p30 streams while running multimodal VLMs + CNNs at **<20 W** (10–100× lower power than cloud).
- **Jun 24, 2025:** Bloomberg reported Ambarella is **working with bankers to explore a potential sale**; shares jumped ~21% (market value ~$2.6B).
- **Q1 FY2026:** revenue **$85.9M (+57.6% YoY)**; edge AI ~75% of revenue.
- **Jul 31, 2026:** the Financial Times reported **NXP was in talks to acquire Ambarella for ~$3.3B**; no agreement had been reached and neither company commented. *([Bits&Chips](https://bits-chips.com/article/nxp-explores-acquisition-of-us-edge-ai-firm-ambarella/); analysis in [EE Times](https://www.eetimes.com/nxp-eying-ambarella-is-it-about-automotive-or-edge-ai/).)*
- **Nov 24, 2026 (Q3 FY2027, quarter ended Oct 31, 2026):** revenue **$115.2M (+6.2% YoY)** with "record edge AI revenue" (share not given) and a 55M+ AI SoC installed base. Q4 FY2027 guidance is **$70–75M**, a sharp sequential drop the release does not explain. The release mentions **no sale or merger**. *([SEC 8-K Ex. 99.1](https://www.sec.gov/Archives/edgar/data/0001280263/000119312526475716/d912526dex991.htm).)*

**Caveat:** the sale exploration (Bloomberg, 2025) and the NXP talks (FT, Jul 2026) are **press reports**; no transaction had been announced as of Nov 30, 2026. Later rumors of additional bidders or "exclusive talks" rest on low-reliability sources and are deliberately not reported here.
