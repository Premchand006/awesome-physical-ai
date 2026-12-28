# EnCharge AI: analog charge-domain in-memory computing

> EnCharge AI is a Princeton spin-out that makes analog in-memory accelerators for on-device AI, including generative AI on laptops. It claims ~20× the performance-per-watt of digital accelerators (vendor figure), using charge-domain compute to avoid the noise of current-based analog.

| | |
|---|---|
| Founded / HQ | 2022 · Santa Clara, CA (Princeton spin-out; Naveen Verma) |
| Architecture | Analog charge-domain in-memory computing (IMC) |
| Edge flagship | EN100 (early-access program; no general availability found as of Nov 2026) |
| Software stack | EnCharge software suite |
| Primary market | AI PCs, laptops, workstations |
| Main advantage | ~20× performance-per-watt via precise charge-based compute (vendor claim) |

## History
Spun out of Princeton in 2022, EnCharge has raised $144M total, including a $100M Series B (Feb 2025, led by Tiger Global) and an $18.6M DARPA grant. Investors include Samsung Ventures, IQT, RTX Ventures, and HH-CTBC (Foxconn/CTBC).

## Architecture
EnCharge's IMC uses metal-wire switched-capacitor (charge-based) compute rather than current-based analog. Charge is more robust to process/temperature variation than current, which the company argues solves analog AI's historical precision problem while keeping its efficiency.

## Flagship products (verified)
| Product | AI perf | Precision | Power | Memory | Notes |
|---|---|---|---|---|---|
| EN100 (M.2) | 200+ TOPS | precision not stated by vendor (analog charge-domain) | 8.25 W | 32 GB LPDDR (up to 68 GB/s) ([EN100 product page](https://en100.enchargeai.com)) | for laptops; single chip |
| EN100 (PCIe) | ~1 PetaOPS | precision not stated by vendor | up to 40 W | 128 GB LPDDR (272 GB/s total) | 4 NPUs; workstation |

~30 TOPS/mm² density (vendor figure). The launch materials do not state the bit-precision behind the TOPS figure ([Business Wire, May 29, 2025](https://www.businesswire.com/news/home/20250529108055/en/EnCharge-AI-Announces-EN100-First-of-its-Kind-AI-Accelerator-for-On-Device-Computing)); treat it as not comparable to INT8 or INT4 figures from digital parts.

## Software stack
EnCharge software suite for compiling/deploying models to the EN100. Company: [enchargeai.com](https://www.enchargeai.com/).

## News (2025-2026)
- Feb 2025: $100M Series B (Tiger Global).
- May 29, 2025: announced the EN100, an industry-first analog in-memory accelerator for on-device AI; vendor cites up to ~20× better performance per watt. Early Access Program Round 1 was "full," with sign-ups open for Round 2. *([Business Wire](https://www.businesswire.com/news/home/20250529108055/en/EnCharge-AI-Announces-EN100-First-of-its-Kind-AI-Accelerator-for-On-Device-Computing).)*
- As of Nov 2026: no general-availability date, pricing, named customers or third-party benchmark was found, and no funding beyond the Feb 2025 Series B.

Caveat: EN100 performance and the 20× claim are vendor-sourced for a part still in early access; await independent benchmarks.
