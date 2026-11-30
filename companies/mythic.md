# Mythic — Mythic ACE (analog compute-in-memory)

> The analog-AI pioneer. Mythic performs neural-network math in the **analog domain inside flash memory cells**, storing all weights on-chip — a radically different bet on efficiency, revitalized with $125M in fresh funding and expanding into automotive in 2026.

| | |
|---|---|
| **Founded / HQ** | 2012 · Austin, TX (Dave Fick) |
| **Architecture** | **Analog compute-in-memory** (embedded flash) |
| **Edge flagship** | M1076 Analog Matrix Processor (AMP) |
| **Software stack** | **Mythic ACE** + graph compiler |
| **Primary market** | Edge vision, defense; plus automotive (Honda joint development) and data-center chiplets (2026) |
| **Strategic edge** | Analog efficiency; all weights stored on-chip (no external memory) |

## History
Founded in 2012, Mythic nearly collapsed in 2022, was rescued by a **$13M round (March 2023)**, and then staged a major comeback with an **oversubscribed $125M round led by DCVC (Dec 17, 2025)**. Customers include **Lockheed Martin**. In 2026 it used the money to expand rather than to ship a new chip: a Honda automotive joint development (Feb), the acquisition of German processor-IP firm **videantis** (May–Jun) and a Bengaluru Centre of Excellence (Sep).

## Architecture
**Analog compute-in-memory** runs matrix multiplication directly in **embedded-flash** cells, using analog current summation. Because weights live permanently on-chip, there's no weight-streaming traffic — the route to its efficiency claims. The trade-off historically has been analog precision/calibration.

## Flagship products (verified)
| Product | AI perf | Power | Memory | Notes |
|---|---|---|---|---|
| **M1076 AMP** | 25 TOPS (analog) | 3 W | up to 80M weights on-chip | 76 tiles; 40 nm flash |
| **M.2 / PCIe (up to 16 chips)** | up to 400 TOPS (analog) | ~75 W | — | scale-out card |

No next-generation product name, sampling date or independent benchmark had been published as of Nov 2026.

## Software stack
**Mythic ACE** with a graph compiler. Company: [mythic.ai](https://mythic.ai/).

## Latest news (2025–2026)
- **Dec 17, 2025:** **$125M** round led by **DCVC**; Mythic claims a next-gen architecture **~100× more energy-efficient than top GPUs/ASICs** — quantified as **120 TOPS/W** and **17 femtojoules per multiply-accumulate** (≈1,000× less than today's GPUs). *(Mythic press release.)*
- **Feb 6, 2026:** **Honda and Mythic** announced joint development of an analog AI chip for next-generation vehicles; the vendor targets "100,000+ TOPS" of vehicle AI performance (precision not stated), with in-vehicle prototype testing in the late 2020s/early 2030s. *([Business Wire](https://www.businesswire.com/news/home/20260206468111/en/Honda-and-Mythic-Announce-Joint-Development-of-100x-Energy-Efficient-Analog-AI-Chip-for-Next-Generation-Vehicles).)*
- **May–Jun 2026:** acquired **videantis** (Hannover, Germany; digital processor IP), terms undisclosed, targeting automotive, robotics, industrial, defense and data center. *([Taylor Wessing, Jun 2, 2026](https://www.taylorwessing.com/en/insights-and-events/news/media-centre/press-releases/2026/06/mythic-inc-acquires-videantis).)*
- **Sep 2026:** opened a **Bengaluru Centre of Excellence**, planning to quadruple its India team by early 2027. *([CRN Asia](https://www.crnasia.com/india/news/2026/mythic-ai-brings-analogue-ai-chip-development-to-india-with-bengaluru-coe).)*
- **2026:** pitching analog AI "chiplets" for data centers with the same 100× efficiency claim (vendor). *([The Data Center Engineer](https://thedatacenterengineer.com/news/mythic-announces-analog-ai-chiplets-delivering-100x-energy-efficiency-for-data-centers/).)*

**Caveat:** the 120 TOPS/W, 17 fJ/MAC and "100,000+ TOPS" figures are **vendor claims for future parts**, not yet independently benchmarked.
