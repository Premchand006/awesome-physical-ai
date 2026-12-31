# Changelog

All notable changes to this repository are documented here (dates `YYYY-MM-DD`). Follows [Keep a Changelog](https://keepachangelog.com/) loosely.

## [Unreleased]
### Added
- Hardware picker: Jetson AGX Orin, Jetson Orin NX, D-Robotics RDK S100 and S100P, and Arduino VENTUNO Q, with notes on how each power figure was measured. The picker also lists every other part that fits below its top three, and links to the boards it leaves out and to the correction form.
- Hardware comparison: alternatives to Jetson after the July 2026 price increase, with current prices, ROS 2 support, drawbacks and the Open Navigation robot benchmark. Adds Jetson Orin NX, RDK X5, RDK S100, VENTUNO Q, Kria and the AMD X100 developer kit.
- Robot policy speed on real boards: published latency, power and memory for pi0.5, GR00T N1.7, SmolVLA and others on Jetson AGX Thor, AGX Orin and Orin Nano Super, with who measured each figure.
- A checklist for trained policies that fail on the robot.
- Issue forms for corrections, papers, speed measurements and resources. CONTRIBUTING now starts with routes that need no setup and says which file to edit.
- README: "Start here" and "Recent updates" sections, and credit for contributors.
- Papers: 215 papers grouped into 20 scenarios, with venue, awards, citation counts and code links. The data is in `data/papers.yaml` and the page is built by `scripts/generate_papers.py`.
- Future and market: a sourced table of the 21 largest confirmed physical-AI rounds of 2026 (Jan 1 to Dec 13, about $29B combined), with valuations, dates and caveats (NEURA's milestone-based "up to", Generalist's two tranches, Cornerstone's strategic Medtronic investment, Atoms' equity/debt mix). Physical Intelligence (~$1B, close unconfirmed) and FieldAI (~$700M term sheet) are listed separately as reported but not confirmed. Prometheus's $12B Series B and AMI Labs' $1.03B round, both held back in 0.2.0, now have sources and The AMD-World Labs acquisition is added to M&A.
- `llms-full.txt`: the text of the 31 main pages in one file, built from the `llms.txt` index by `scripts/generate_llms_full.py` (`--check` reports when it is stale).
- Website: section links, breadcrumbs, a "last updated" date and a social preview image on every page, plus structured data for articles, breadcrumbs and the hardware dataset. `sitemap.xml` now has dates, taken from git by `scripts/generate_page_dates.py`.
- Hardware comparison: a "Common questions" section on comparing TOPS, independent benchmarks, LLM support and Hailo-8 vs Hailo-10H.
- Concepts: a table of key terms (TOPS, number formats, NPU, IMC, VLA and others).

### Changed
- The guide's title is now "Awesome Physical AI Field Guide".
- The `data` workflow also rebuilds `llms-full.txt` when a page changes on `main`.
- `llms.txt` now links to the GitHub Pages site instead of GitHub file views, with shorter descriptions and a note on quoting TOPS figures.
- Root README: "Two market groups" is now "Three market groups", matching the diagram and the company index, and the opening questions are answered directly. Reworded the openings of the VLA page and five company pages so they make sense on their own.
- Hailo acquisition: cites Microchip's own press release instead of the Nasdaq copy.
- The README links to the hardware picker above the first section.
- Rewrote the prose across the repo in plainer language: removed em dashes, emoji headings and badges, heavy bold, and promotional phrasing. The generated hardware table now labels sources as "independent" or "vendor" and GenAI support as "yes" or "no".
- `data` workflow: the rolling "Stale data check" issue is now opened only when something is stale, and closed automatically when nothing is. `scripts/staleness.py` writes `stale_count` to `GITHUB_OUTPUT`.

### Fixed
- NVIDIA page: AGX Orin now has a price instead of "$$$", and Orin NX is listed. The AMD page has X100 specifications and the developer kit price.
- Memory in the summary tables: DeepX DX-M1 has 4 GB LPDDR5 and SiMa.ai Modalix modules have 8 or 32 GB. The tables said "n/a" and "on-chip".
- The pull request template listed options that do not exist in this repo, and the README pointed to empty issue lists.
- Prices: NVIDIA raised Jetson prices in July 2026 (AGX Thor dev kit $5,499, T4000 $2,999 at 1k units, Orin Nano Super $399). The Raspberry Pi AI HAT+ 2 is now $200. Added prices for Hailo-10H, DeepX DX-M1 and Axelera Metis.
- The Hailo-8 M.2 price was really the price of the Raspberry Pi AI HAT+. It is now $169.
- EnCharge EN100: the M.2 card has up to 68 GB/s of memory bandwidth (272 GB/s is the four-chip PCIe card), and the architecture page no longer says all its weights stay on-chip.
- Jetson T4000 power range is 40-70 W, not 40-75 W.
- Hardware picker: choosing Hailo had no effect, and Qualcomm was offered although it has no parts in the data. The ecosystem list now comes from the data.
- Website: the papers page had the homepage's title, every page had two top-level headings, and the links to `data/hardware.yaml` and `scripts/generate_tables.py` were dead.
- Website: the homepage header and the diagrams now render, and each page has its own search description.

### Planned
- Add independent third-party benchmarks for Axelera, SiMa, DeepX, and EnCharge as they are published. *(As of 2026-11-30 the only one is a hobbyist power study of Axelera Metis on Hackster; no MLPerf edge submissions from these vendors were found.)*
- Add independent benchmarks for the new embedded-SoC incumbents (NXP, TI, Renesas, AMD, Horizon/D-Robotics, Rockchip, MediaTek, Coral NPU, BrainChip, Black Sesame); none existed as of 2026-11-30.
- Expand applications with more named deployments per vertical (smart cities/security and retail were not re-assessed in 0.2.0).
- Re-check held-back items once primary sources appear (see the 0.2.0 notes below).

## [0.2.0] - 2026-11-30
### Changed
- Corporate-status corrections: Hailo is now a Microchip business (acquisition closed 2026-09-21); Blaize profile rewritten for its Q3 2026 revenue collapse, guidance cuts, DOJ subpoenas/SEC requests and two class actions; Groq recast as an inference cloud ("neocloud") with its LPU IP licensed to NVIDIA (deal reported at $17-20B, DOJ probe reported 2026-09-09, Delaware shareholder suit); Ambarella updated for the FT-reported NXP talks (no deal announced) and Q3 FY2027 results; Tenstorrent gains its Series E (amount conflicts across sources: $1.5B vs ~$1.29B), Blackhole GA and pricing.
- Every existing profile gained a dated 2026 news block: NVIDIA (T4000/T3000/T2000, Orin Nano 2, JetPack 7.2.1, Cosmos 3, GR00T N1.7/2, MLPerf v6.1), Qualcomm (Dragonwing IQ10, Q-2390/IQ-2390; removed the "doesn't chase industrial sockets" line), Intel (Panther Lake NPU 5, OpenVINO 2026.4, Robotics AI Suite 2026.2, DeepX MOU), Axelera (Europa moved to shipping since 2026-09-15; hobbyist Metis power study), SiMa.ai ($150M Series C at $1.45B, Palette Neat), DeepX (DX-M2 design complete, Intel Korea OpenVINO MOU; IPO line softened), Mythic (Honda JDA, videantis, Bengaluru CoE), MemryX (MX4 roadmap).
- EnCharge precision fix: EN100 TOPS now say "precision not stated by vendor"; no GA found.
- Intel deprecations: Open Model Zoo reworded: removed from the OpenVINO docs, but the GitHub repo is still maintained (checked 2026-11-30).
- Renames table in the root README: added Hailo to Microchip, Groq neocloud, Coral NPU, NVIDIA Model Optimizer, LiteRT Torch, Cosmos 3, GR00T N1.7 in LeRobot, ROS 2 Lyrical Luth, Foxglove SDK, EDGE AI Foundation; each with a source.
- Removed unsourced claims: the Goldman Sachs ">$50B cumulative humanoid investment by 2030" line (root README and future-and-market), the "China targets 10,000+ humanoids in 2025" milestone, and the DeepX "2026 IPO at ~KRW 1T" figure.
- Fixed the duplicate Intel link in `companies/README.md`; corrected the "6-way" taxonomy count (the table already had seven rows; now ten).
- `data/hardware.yaml`: Axelera Europa set to `available` (64 GB per AIPU), Hailo rows renamed to "Hailo (Microchip)", AI HAT+ 2 memory/price conflicts annotated, EnCharge precision note, Metis independent-benchmark note; regenerated the table and picker JSON.
- Folded in the previously unreleased items: Intel profile linked from the company index and taxonomy; README banner alt text, "last reviewed" date and "How to Cite"; `CITATION.cff`, `llms.txt`, and GitHub Pages `_config.yml`.

### Added
- 10 new company profiles for embedded-SoC incumbents: NXP, Texas Instruments, Renesas, AMD, Horizon Robotics / D-Robotics, Rockchip, MediaTek, Google Coral NPU, BrainChip and Black Sesame, plus an "Embedded SoC incumbents (robot-grade)" comparison table and a Tesla AI5 context box.
- Three taxonomy categories: reconfigurable dataflow (Renesas DRP-AI), event-based neuromorphic (BrainChip), open RISC-V NPU IP (Coral NPU).
- Hardware comparison: Status column on every curated table; Jetson T4000/T3000/T2000/Orin Nano 2, Qualcomm IQ10, D-Robotics RDK S100P, NXP Ara-2, BrainChip AKD1500, Rockchip RK1828 rows; an embedded-SoC table; Tenstorrent Blackhole and Europa server-card rows; MLPerf v6.0/v6.1 coverage and a new "audited, vendor-submitted" label. Jetson T4000 added to `data/hardware.yaml`.
- VLA and world models: License/access column, three-style framing (single-network, dual-system, world-action model), Cosmos 3, GR00T N1.6/N1.7/2, Gemini Robotics 1.5-2.5, Helix 2.5, π0.6/π0.7 and the Pi API, OpenVLA-OFT, X-VLA, MolmoAct 2, LeRobot v0.6.0, LIBERO saturation and newer benchmarks, Genie 4, a "Data and simulation" subsection (GR00T 2 data mix, Newton in Isaac Lab 3.0 beta).
- Applications: deployment-status table with named, dated anchors per vertical (Waymo, Amazon, IFR, Walmart/Zipline, Intuitive, Carbon Robotics) and a humanoid deployed-vs-pilot-vs-announced table.
- Future and market: IFR 2025 actuals, Crunchbase H1 2026 funding record and largest rounds, M&A (SoftBank-ABB, Skild-Zebra, Microchip-Hailo), 2026 milestones.
- Awesome list: eight new sections (edge inference and compilers, model optimization, robotics software, visualization, low-cost hardware, courses and books, communities, other awesome lists) and additions to existing ones, 73 new entries in all.
- `.lycheeignore` exclusions for bot-blocked but valid domains (raspberrypi.com, mitpress.mit.edu, mlcommons.org, therobotreport.com, docs.ros.org).

### Held back (pending primary sources)
- Rumors of additional Ambarella bidders/"exclusive talks", a Groq "$650M raise after the collapse", a Blaize Nasdaq deficiency notice/reverse split, Figure "350+ units", a "commercial fleet" at BMW, Prometheus "$12B Series B", Mythic's SST memBrain license and Defense Advisory Board, a Tenstorrent p150 core-count cut, an AMI Labs $1.03B raise, unofficial π0.6 re-implementations, and funding figures for Field AI, Dyna and The Bot Company.

## [0.1.0] - 2026-06-03
### Added
- Initial release: 12 company deep-profiles (NVIDIA, Intel, Qualcomm, Hailo, SiMa.ai, Axelera, Blaize, DeepX, MemryX, Mythic, EnCharge, Ambarella) plus Groq/Tenstorrent datacenter context.
- Master comparison table with the two-market split and a six-way architecture-philosophy taxonomy.
- Hardware comparison tables with vendor-vs-independent benchmark labeling.
- VLA and World Foundation Model coverage (OpenVLA, pi0, SmolVLA, GR00T, Cosmos, LeRobot).
- Applications by vertical; future and market section with sourced ranges.
- Curated awesome list, renames-and-deprecations page, CI (awesome-lint + lychee), and contribution scaffolding.

[Unreleased]: https://github.com/Premchand006/awesome-physical-ai/commits/main
[0.2.0]: https://github.com/Premchand006/awesome-physical-ai/releases
[0.1.0]: https://github.com/Premchand006/awesome-physical-ai/releases
