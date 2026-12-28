# Applications and use cases

Where Physical AI is deployed today, by vertical. Each row pairs the use case with the kind of hardware ([companies](../companies/README.md)) and models ([VLA and world models](../vla-and-world-models/README.md)) behind it, plus a named, dated source for its deployment status (reviewed 2026-11-30).

Status labels: "Deployed at scale" means commercial operation with many units or routes. "Commercial-limited" means paid service with a small fleet or few sites. "Pilot" means an on-site trial or a limited production pilot. "Announced" means plans, pre-orders or committed orders.

## By vertical
| Vertical | What Physical AI does | Typical compute and models | Status (Nov 2026) | Named source (dated) |
|---|---|---|---|---|
| Humanoid robots | general-purpose manipulation, locomotion, VLA policies | Jetson Thor-class; GR00T N1.7, Gemini Robotics 2, Helix 02 / 2.5 | Pilot | Figure 03 at BMW Spartanburg from Jun 2026, no robot count disclosed ([BMW PressClub](https://www.press.bmwgroup.com/global/article/attachment/T0458778EN/651496)); see the [humanoid table](#humanoids-deployed-vs-pilot-vs-announced) |
| Autonomous mobile robots (AMRs) and logistics | warehouse logistics, navigation, picking | Jetson, TI TDA4, SiMa.ai, Hailo; fleet foundation models (Amazon DeepFleet) | Deployed at scale | Amazon's one-millionth robot and DeepFleet, Jul 2025, no 2026 count found ([TechCrunch](https://techcrunch.com/2025/07/01/amazon-deploys-its-one-millionth-robot-releases-generative-ai-model)); Amazon Proteus runs a TI TDA4VM ([TI SBAA733](https://www.ti.com/lit/sbaa733)) |
| Manufacturing | defect detection, predictive maintenance, robotic assembly | Hailo, Axelera, SiMa.ai; robot foundation models | Deployed at scale | IFR: 5.08M industrial robots in operation and 603,307 installed in 2025 (Sep 24, 2026) ([IFR](https://ifr.org/ifr-press-releases/five-million-robots-now-operate-in-factories-globally)) |
| Automotive and autonomous driving | perception, driver monitoring, ADAS, robotaxis, autonomous trucking | Ambarella, Qualcomm, NVIDIA, TI TDA5 | Deployed at scale (robotaxi) | Waymo passed 500,000 fully autonomous paid rides per week in Alphabet's Q1 2026 report ([Alphabet 8-K Ex. 99.1](https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000043/googexhibit991q12026.htm)). Zoox (Las Vegas) and Aurora (driverless trucks) run smaller commercial fleets; this comes from an aggregator and is unverified ([TheChargePort tracker](https://thechargeport.com/robotaxi-tracker)) |
| Drones and UAVs | inspection, mapping, delivery, obstacle avoidance | Jetson, Hailo | Deployed at scale (delivery) | Walmart passed 1M drone deliveries from 66 stores on May 29, 2026 ([DroneXL](https://dronexl.co/2026/05/31/walmart-1m-drone-deliveries-40/)); Zipline reached ~2.5M cumulative deliveries by Nov 2026 ([Inc.](https://www.inc.com/michael-rapkin/zipline-drone-delivery-amazon-prime-air-uber-eats-wing-faa/91430551)); Amazon announced Prime Air expansion to nearly 500 cities on Aug 19, 2026 ([CNBC](https://www.cnbc.com/2026/08/19/amazon-plans-drone-expansion-as-top-exec-projects-1-million-deliveries.html)) |
| Smart cities and security | video analytics, traffic, anomaly detection | Ambarella, Hailo, Axelera | steady; privacy rules push inference onto the device. Not re-assessed in 2026, and no named, dated deployment was sourced | n/a |
| Healthcare and surgical | surgical robotics, monitoring, imaging | NVIDIA Holoscan, edge SoCs | Deployed at scale | 12,094 da Vinci systems installed at Sep 30, 2026; 315 of Q3's 546 placements were da Vinci 5 ([Intuitive Q3 2026](https://investor.intuitivesurgical.com/news-releases/news-release-details/intuitive-announces-third-quarter-earnings-6)) |
| Retail | checkout-free stores, footfall, shelf analytics | Hailo, Qualcomm | large computer-vision user (not re-assessed in 2026) | n/a |
| Agriculture | crop monitoring, autonomous machinery, yield analysis | Jetson, edge NPUs | Commercial (retrofit kits) | Carbon Robotics AutoTractor autonomy kit for John Deere 6R/8R tractors, launched Mar 31, 2025 ([Business Wire](https://www.businesswire.com/news/home/20250331885666/en/Carbon-Robotics-Introduces-the-First-and-Only-Tractor-Autonomy-Solution)) |

## Humanoids: deployed vs pilot vs announced
No Western humanoid was deployed at fleet scale as of Nov 2026. Most "deployed" humanoid claims refer to single-site logistics tasks with undisclosed robot counts.

| Company | Robot / model | Status (Nov 2026) | What the primary source says | Source |
|---|---|---|---|---|
| Figure AI | Figure 03 + Helix 02 | Pilot | BMW announced on Jun 25, 2026 that Figure 03 would do parts sequencing at Spartanburg, in a release titled "BMW Group advances the use of Physical AI in production". The release gives no robot count and no commercial terms. | [BMW PressClub](https://www.press.bmwgroup.com/global/article/attachment/T0458778EN/651496); [Figure](https://www.figure.ai/news/f-03-at-bmw) |
| Tesla | Optimus | Internal production; no external deliveries confirmed | A Tesla 8-K exhibit states "Optimus production began in Fremont on our high-volume lines" | [Tesla 8-K exhibit](https://www.sec.gov/Archives/edgar/data/0001318605/000162828026066738/exhibit9914.htm) |
| Boston Dynamics (Hyundai) | Atlas (electric, production version) | Announced, units committed | All 2026 units are committed to Hyundai's training center and Google DeepMind | [New Atlas](https://newatlas.com/ai-humanoids/boston-dynamics-production-atlas-hyundai/) |
| Unitree | G1, H-series | Shipping in volume, mostly to research and education | Listed on Shanghai's STAR Market on Aug 19, 2026 (688836; ~RMB 6.1B raised). Its prospectus shows 73.6% of humanoid revenue from research and education and only 9.0% from industrial customers. | [Caixin](https://www.caixinglobal.com/2026-06-02/humanoid-robot-maker-unitree-advances-toward-618-million-shanghai-ipo-102449940.html); [China Daily Asia](https://www.chinadailyasia.com/hk/article/637708) |

Unitree's revenue split is the clearest evidence that unit volume and productive deployment are not the same thing. Not in the table: Agility Digit's multi-site record, AgiBot's cumulative-unit claims, UBTech's order books and 1X NEO's sold-out claim. As of Nov 2026 these rest on aggregators or company statements with no primary confirmation, so check each company's own releases before citing them.

## Real-world examples
- Humanoids: Figure (Helix dual-system VLA; Figure 03 pilot at BMW), Tesla Optimus (internal production), Unitree G1, Boston Dynamics Atlas (all-electric; runs Jetson Thor according to NVIDIA in Aug 2025, not re-verified in 2026), Agility Digit.
- Autonomous trucking: Kodiak Robotics builds on Ambarella edge SoCs (from a 2025 source, not re-verified in 2026).
- Surgical robotics: Intuitive (12,094 da Vinci systems, Sep 2026), CMR Surgical and Medtronic platforms use edge AI for real-time guidance.
- Logistics: Amazon (1M+ robots, DeepFleet) and others run large AMR fleets with on-device perception.

## Research by application
The papers page groups current research by use case: [humanoids](../papers/README.md#humanoids), [factory, assembly and warehouse](../papers/README.md#factory-assembly-and-warehouse), [driving](../papers/README.md#autonomous-driving), [drones](../papers/README.md#drones), [surgery and care](../papers/README.md#surgery-and-care) and [agriculture](../papers/README.md#agriculture). These are research results, not deployments.

## Why on-device, not cloud
Each of these closes a real-time control loop and handles sensitive data (faces, patients, factory IP, road scenes). They need bounded latency, privacy, and the ability to keep working offline, which is the case for edge inference made in [concepts](../concepts/README.md).

## The common pattern
```mermaid
flowchart LR
    SENSE[Perceive\nmulti-camera + depth + IMU] --> THINK[Reason\nVLA / detector / SLAM]
    THINK --> ACT[Act\nmotion policy / control]
    ACT --> ENV[(Physical world)]
    ENV -.feedback.-> SENSE
```

Market figures and the growth case are in [future-and-market](../future-and-market/README.md).
