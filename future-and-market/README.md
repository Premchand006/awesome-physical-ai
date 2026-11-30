# Future & Market

Why Physical AI is widely considered the next major growth frontier in computing — with the numbers, the milestones, and the honest caveats (reviewed 2026-11-30).

## Why it's considered futuristic and high-growth
- **The labor-market thesis:** proponents (NVIDIA's Jensen Huang among the loudest) argue that intelligent machines could address a multi-trillion-dollar global labor market — a far larger TAM than software alone.
- **The "ChatGPT moment" framing:** at CES 2025 (Jan 6, 2025), Huang argued that "the ChatGPT moment for general robotics is just around the corner" — i.e., that foundation models + simulation + edge compute have reached the point where general-purpose robots become practical.
- **The enabling stack matured at once:** capable VLA policies ([OpenVLA, π0, GR00T](../vla-and-world-models/README.md)), world models for synthetic data ([Cosmos](../vla-and-world-models/README.md)), and edge silicon powerful enough to run them ([Jetson Thor, Hailo-10H](../companies/README.md)) all arrived together in 2024–2026.
- **The money followed in 2026:** robotics venture funding hit a record in the first half of the year (below), and OEMs now use the term in official communications — BMW titled its Figure 03 announcement "BMW Group advances the use of Physical AI in production" ([BMW PressClub, Jun 2026](https://www.press.bmwgroup.com/global/article/attachment/T0458778EN/651496)).

## Measured activity first: IFR actuals
Before the forecasts, the hard data. The International Federation of Robotics' *World Robotics 2026* report (Sep 24, 2026) counts what was actually installed ([IFR](https://ifr.org/ifr-press-releases/five-million-robots-now-operate-in-factories-globally)):

| Measure (industrial robots) | 2025 actual | Change |
|---|---|---|
| New installations worldwide | **603,307** | +11% |
| Operational stock | **5,079,078** (first time above 5M) | +9% |
| China's share of installations | ~59% | — |

## Market size forecasts (cite the range — estimates diverge by 10×+)
Analysts define "Physical AI" differently (software only, robots only, or the full embodied-intelligence stack), so figures vary widely. Present a **range**, not a single number:

| Scope / source | ~2025 | Out-year | CAGR |
|---|---|---|---|
| Conservative (MarketsandMarkets-style) | ~$0.89B | $15.28B (2032) | ~47% |
| Mid (SNS Insider) | $5.23B | $49.73B (2033) | ~32.5% |
| Mid (Cervicorn) | $5.13B | $68.54B (2034) | ~33.5% |
| Aggressive (Kaiso Research) | $81.4B | $1,145B (2035) | ~33.5% |
| Automotive subset (PwC Strategy&) | — | ~€171B (2030) | — |

No updated 2026 analyst estimate was found to add to or replace these rows. (An earlier version of this page cited a Goldman Sachs projection of cumulative humanoid investment above $50B by 2030; no source for it could be retrieved, so it has been removed until one is.)

## Funding and M&A (2025–2026)
- **Record venture funding:** Crunchbase counts **$18.8B of robotics venture funding in H1 2026** (to ~mid-June), already above the **$15B** raised in all of 2025 and the prior $14.1B peak (2021) ([Crunchbase News, Jun 22, 2026](https://news.crunchbase.com/robotics/startup-venture-funding-surges-2026-data/)).
- **Largest 2026 rounds** (same Crunchbase source unless noted): Skild AI **$1.4B** at >$14B (Jan, SoftBank-led); Saronic **$1.75B** (Mar, autonomous vessels); Neura Robotics up to **$1.4B** (Jun); Mind Robotics **$500M + $400M** (Mar and May); Apptronik **$520M** Series A extension (Feb); Genesis AI **$500M** Series A at $3.5B (Nov 17, 2026 — [Robotics Tomorrow](https://www.roboticstomorrow.com/news/2026/11/17/genesis-ai-raises-500m-series-a-at-35b-valuation-to-master-human-level-dexterity-in-general-purpose-robots-and-deploy-at-scale/27402)).
- **Robot-brain companies are buying deployment channels:** Skild AI acquired Zebra Technologies' robotics unit (Apr 2026), and Symbotic acquired Fox Robotics (Feb 2026) ([Crunchbase News](https://news.crunchbase.com/robotics/startup-venture-funding-surges-2026-data/)). Money is shifting from humanoid hardware toward robot-foundation-model software and the routes to deploy it.
- **Strategic M&A:** SoftBank agreed to buy **ABB Robotics for $5.375B** (announced Oct 8, 2025; closing not confirmed as of Nov 2026), with Masayoshi Son saying "SoftBank's next frontier is Physical AI" ([Tech.eu](https://tech.eu/2025/10/08/softbank-bets-on-physical-ai-with-5-4b-acquisition-of-abb-s-robotics-division/)). In silicon, NXP closed the $307M Kinara acquisition (Oct 2025) and Microchip closed its Hailo acquisition (Sep 21, 2026) — see [companies](../companies/README.md).
- **Exit:** Unitree listed on Shanghai's STAR Market on Aug 19, 2026, raising ~RMB 6.1B ([Caixin](https://www.caixinglobal.com/2026-06-02/humanoid-robot-maker-unitree-advances-toward-618-million-shanghai-ipo-102449940.html)).

## Milestones & facts (a short history)
- **2023** — RT-2 (Google DeepMind) demonstrates the VLA paradigm: a single model mapping vision+language to robot actions.
- **2024** — OpenVLA (7B, open) and π0 push open and SOTA policies; NVIDIA Cosmos world-model platform announced.
- **Jan 2025** — Huang's CES keynote reframes robotics as NVIDIA's next frontier; Blaize becomes the first AI-chip startup to go public via SPAC.
- **Mid-2025** — Hailo-10H GA brings generative AI to edge accelerators; SiMa.ai, EnCharge, and Axelera ship/announce next-gen parts.
- **Late 2025** — Mythic raises $125M for analog AI; Qualcomm enters the data center; Boston Dynamics' electric Atlas runs Jetson Thor; SoftBank agrees to buy ABB Robotics.
- **Early 2026** — Raspberry Pi AI HAT+ 2 (Hailo-10H) puts on-device GenAI on a $130 add-on (launch price); DeepX enters mass production (~Apr 2026).
- **Jun 1, 2026** — NVIDIA **Cosmos 3** merges world generation, reasoning and action prediction in one open model ([NVIDIA Newsroom](https://nvidianews.nvidia.com/news/nvidia-launches-cosmos-3-the-open-frontier-foundation-model-for-physical-ai)).
- **Jul 30, 2026** — Google DeepMind **Gemini Robotics 2** brings whole-body humanoid control ([DeepMind](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots)).
- **Aug 19, 2026** — **Unitree** IPO on the STAR Market.
- **Sep 21, 2026** — **Microchip completes its acquisition of Hailo** ([Nasdaq](https://www.nasdaq.com/articles/microchip-technology-completes-acquisition-hailo)).
- **Sep 24, 2026** — IFR reports more than **5 million** industrial robots in operation.
- **Nov 2026** — NVIDIA announces **GR00T 2**, a world-action model ([project page](https://research.nvidia.com/labs/gear/gr00t-2)).

Industry scale signal: **2.2M+ developers across 7,000 companies** build on NVIDIA's robotics/Jetson stack.

## Honest caveats
- **The market numbers are not reliable to one significant figure** — they disagree by an order of magnitude. Use them for direction, not precision, and always cite scope + source + year. Prefer measured anchors (IFR installations, Waymo rides, Intuitive's installed base — see [applications](../applications/README.md)).
- **Humanoid timelines are contested.** Production claims (e.g., Tesla Optimus) are often vendor-stated; independent verification lags, and most humanoid "deployments" in 2026 are pilots with undisclosed robot counts.
- **Funding figures move fast.** Several widely shared 2026 round sizes appear only in aggregator trackers and are deliberately not repeated here.
- **Hardware claims are vendor-sourced** unless a third party has tested them (see the [hardware comparison](../hardware-comparison/README.md) caveats).

➡️ The companies driving this: [companies](../companies/README.md). The latest verified news: [../awesome-resources/README.md](../awesome-resources/README.md) and the news section of the main README.
