# BrainChip — MetaTF (Akida event-based neuromorphic)

> The neuromorphic specialist. BrainChip's **Akida** processors compute only when input events change, targeting sub-300 mW always-on sensing — and in 2026 the AKD1500 finally shipped on plug-in M.2 and PCIe cards.

| | |
|---|---|
| **Founded / HQ** | ASX-listed · Australia / Laguna Hills, CA |
| **Architecture** | **Event-based neuromorphic** processor |
| **Edge flagship** | Akida **AKD1500** |
| **Software stack** | **MetaTF** |
| **Primary market** | Always-on sensing, battery devices, legacy industrial-system retrofit |
| **Strategic edge** | Sub-300 mW inference plus an IP-licensing model |

## History
BrainChip sells Akida both as chips and as licensable IP. It announced a **$25M raise on Dec 10, 2025** ahead of CES ([Business Wire](https://www.businesswire.com/news/home/20251210514718/en/BrainChip-Announces-25-Million-USD-Funding-Ahead-of-CES-to-Power-Next-Gen-Edge-AI); [SiliconANGLE](https://siliconangle.com/2025/12/10/brainchip-lands-25m-bring-neuromorphic-ai-edge/)), and has licensed **Akida 2** IP to EDGEAI on a royalty model ([Small Caps](https://smallcaps.com.au/article/brainchip-licenses-akida-2-ip-to-edgeai-targeting-future-royalties)).

## Architecture
**Event-based neuromorphic** compute processes sparse spikes or events rather than dense frames, so power scales with activity. This guide lists it as its own **event-based neuromorphic** category. It suits wake-word, anomaly and presence detection rather than large VLA models.

## Flagship products (vendor-claimed)
| Product | AI perf | Precision | Power | Price | Status |
|---|---|---|---|---|---|
| **AKD1500 (M.2 2230 B+M card)** | ~800 GOPS (~0.8 TOPS) | event-based; bit-width not stated in sources | <300 mW | $129 | available (Jul 2026) |
| **AKD1500 (PCIe card)** | ~800 GOPS | same | ~250 mW typ @400 MHz | $149 | available (Sep 2026) |

The chip sampled in late 2025 with volume production slated for Q3 2026 ([CNX Software, Nov 18, 2025](https://www.cnx-software.com/2025/11/18/brainchip-akd1500-pcie-spi-edge-ai-co-processor-to-power-battery-operated-wearables-and-iot-devices/); [CNX Software, Sep 21, 2026](https://www.cnx-software.com/2026/09/21/brainchip-akd1500-m-2-and-pcie-edge-ai-cards-brainboard-1500-spi-module/)). The M.2 card is pitched at adding AI to legacy industrial systems ([Embedded Computing Design](https://embeddedcomputing.com/technology/processing/chips-and-socs/brainchip-akd1500-brings-plug-and-play-edge-ai-to-legacy-industrial-systems-with-m2-form-factor)).

## Software stack
**MetaTF** converts and quantizes models for Akida.

## Latest news (2025–2026)
- **Dec 10, 2025:** $25M funding announced. *([Business Wire](https://www.businesswire.com/news/home/20251210514718/en/BrainChip-Announces-25-Million-USD-Funding-Ahead-of-CES-to-Power-Next-Gen-Edge-AI).)*
- **Jul–Sep 2026:** AKD1500 M.2 ($129) and PCIe ($149) cards ship. *([CNX Software](https://www.cnx-software.com/2026/09/21/brainchip-akd1500-m-2-and-pcie-edge-ai-cards-brainboard-1500-spi-module/).)*

**Caveat:** GOPS on an event-based processor is **not comparable** to dense INT8 TOPS. No independent benchmark was found as of Nov 2026.
