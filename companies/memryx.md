# MemryX — MemryX SDK (at-memory dataflow)

> The developer's favorite. MemryX pairs an at-memory dataflow accelerator with a genuinely **open-source SDK** and a sub-ten-minute setup — the easiest discrete NPU to actually get running — and has a data-center roadmap (MX4) on top.

| | |
|---|---|
| **Founded / HQ** | spun out of the University of Michigan · USA |
| **Architecture** | At-memory **dataflow** |
| **Edge flagship** | MX3 (M.2 module) |
| **Software stack** | **MemryX SDK** (open-source runtime + compiler + simulator) |
| **Primary market** | Developer / edge vision; data-center AI on the MX4 roadmap (2027–2028) |
| **Strategic edge** | Easiest onboarding; open-source stack; bit-accurate simulator |

## History
MemryX commercialized University of Michigan research into an at-memory dataflow accelerator, prioritizing developer experience over peak TOPS. Independent reviewers consistently highlight how quickly it runs out of the box. On **Dec 26, 2025** it unveiled the **MX4** roadmap aimed at data-center AI ([PR Newswire](https://www.prnewswire.com/news-releases/memryx-unveils-mx4-roadmap-enabling-distributed-asynchronous-dataflow-for-highly-efficient-data-center-ai-302649698.html)).

## Architecture
The **MX3** stores weights on-chip next to the compute (at-memory dataflow), streaming activations between stages. With no external DRAM, it is extremely efficient for small/medium CNNs but **memory-limited for large transformers** (~10.5M 8-bit params/chip). The **MX4** roadmap addresses exactly that limit with direct-to-tile 3D memory (~5 µm hybrid-bonding interface) and a distributed asynchronous dataflow design that reuses the MX3 software stack.

## Flagship products (verified)
| Product | AI perf | Precision | Memory | Power | Price |
|---|---|---|---|---|---|
| **MX3 (single chip)** | 6 TOPS | 4/8/16-bit + BF16 | on-chip (10.5M params) | low | — |
| **MX3 M.2 module (4 chips)** | 24 TOPS | same | ~42M params total | 6–8 W | ~$149 |
| **MX3 (max interconnect)** | up to 96 TOPS (16 chips) | same | — | — | — |
| **MX4 (roadmap)** | not published | not published | 3D memory; configurations >1 TB planned | — | test chip 2026, sampling 2027, production 2028 |

## Software stack
**MemryX SDK** — open-source C++/Python runtime, kernel driver, and a **bit-accurate simulator** (version 2.2 per the original profile; the current version was not re-verified in Nov 2026). Site: [memryx.com](https://memryx.com/) · GitHub: [github.com/memryx](https://github.com/memryx).

## Latest news (2025–2026)
- SDK 2.x with the open runtime and simulator; growing hobbyist adoption.
- **Dec 26, 2025:** **MX4 roadmap** — 2026 test chip with an undisclosed 3D-memory partner, first customer sampling in 2027, production in 2028. MemryX also claims MX3 delivers >20× better perf/W than mainstream GPUs on targeted inference (vendor claim). *([PR Newswire](https://www.prnewswire.com/news-releases/memryx-unveils-mx4-roadmap-enabling-distributed-asynchronous-dataflow-for-highly-efficient-data-center-ai-302649698.html).)*
- No funding, MX4 test-chip status or SDK release news for Jun–Nov 2026 was found in the 2026-11-30 review.

> **Independent note:** Phoronix and reviewer Anton Maltsev praise the **<10-minute setup** and **truly open-source SDK** (its standout edge), while noting it is **slower than Hailo/Axelera** and constrained on large models. This is one of the few accelerators with genuinely independent hands-on coverage.
