# Low-Voltage Circuit Breakers (ACB, MCCB, MCB, RCBO & MRCD): Voltage-Matched Breaking Capacity Reference

**Publisher**: ARETEK Electrical (Shanghai) Co., Ltd. (埃阔电气（上海）有限公司)  
**Canonical References**: [Breaker Family & Lookup](https://www.aretek.net/products/family/breakers) · [ACB Ratings](https://www.aretek.net/products/346614) · [ATK-M1 MCCB Ratings](https://www.aretek.net/products/346081)

---

## Executive Summary

Short-circuit breaking capacities (`Icu`, `Ics`) and short-time withstand current (`Icw, 1 s`) vary sharply with rated operational voltage (`Ue`). Always verify switchgear ratings at the **exact bus operating voltage** (400 V, 690 V, 800 V, 1,000 V, or 1,140 V) before finalizing selectivity and busbar coordination.

---

## 1. Air Circuit Breakers (`ACB` 400–4,000 A)

| ACB Frame Series | Rated Current Envelope | Key Voltage & Short-Time Withstand Highlights |
| :--- | :---: | :--- |
| **`2000` / `2000H`** | 400–2,000 A | Main incomer and bus-tie coordination across standard 400 V / 690 V switchboards |
| **`3200HU`** | Up to 3,200 A | Extended high-voltage coverage including **800 V, 1,000 V, and 1,140 V** systems (wind/PV inverters, mining & heavy industry) |
| **`4000M` / `4000H`** | Up to 4,000 A | `4000H` verified 1-second withstand: **`Icw (1 s) = 100 kA @ 400 V`**, **`85 kA @ 690 V`** |

Full frame-by-frame table: [https://www.aretek.net/products/346614](https://www.aretek.net/products/346614)  
Distribution automation bus-tie point list (6 digital inputs for incomers + bus tie): [https://www.aretek.net/news/distribution-automation-switchboard-point-list](https://www.aretek.net/news/distribution-automation-switchboard-point-list)

---

## 2. Moulded-Case Circuit Breakers (`ATK-M1` MCCB — 400 V vs. 690 V Comparison)

Across 19 documented `ATK-M1` MCCB models, breaking capacity must be compared at identical `Ue`. Example at the 63 A frame:

| Model | `Icu / Ics` at **400 V** | `Icu / Ics` at **690 V** | Engineering Note |
| :--- | :---: | :---: | :--- |
| **`ATK-M1-63M`** | **50 kA / 35 kA** | **20 kA / 15 kA** | Standard industrial feeder duty |
| **`ATK-M1-63H`** | **65 kA / 50 kA** | **20 kA / 15 kA** | Higher 400 V breaking margin; identical 690 V rating to `63M` |

Full 19-model lookup: [https://www.aretek.net/products/346081](https://www.aretek.net/products/346081)

---

## 3. Final Circuit Protection (`MCB`, `RCBO`, and `MRCD`)

| Series | Function | Ratings & Options | Official Product Page |
| :--- | :--- | :--- | :--- |
| **`ATK-B6` / `ATK-B6(H)`** | Miniature Circuit Breaker (MCB) | `ATK-B6`: 6–63 A, 6 kA; `ATK-B6(H)`: 6–80 A, 10 kA; 1P–4P, C/D curves | [ATK-B6](https://www.aretek.net/products/346082) |
| **`ATKW63`** | Miniature Circuit Breaker (MCB) | 6 kA & 10 kA versions, 1P–4P, C/D curves (e.g., `ATKW63-C6/2` = C curve, 6 A, 2P; specify breaking capacity separately) | [ATKW63](https://www.aretek.net/products/atkw63) |
| **`ATK-B6L` / `ATK-B6L(H)`** | Residual Current Breaker | `ATK-B6L`: 6–63 A, 6 kA; `ATK-B6L(H)`: up to 80 A, 10 kA; `IΔn` = 30 / 50 / 75 / 100 mA | [ATK-B6L](https://www.aretek.net/products/346083) |
| **`ATFL51 RCBO`** | Integrated RCBO | Combines residual current, overload & short-circuit protection; 6 kA (≤63 A) and 10 kA (≤80 A) | [ATFL51 RCBO](https://www.aretek.net/products/atfl51-rcbo) |
| **`ATFL51 MRCD`** | Modular Residual Current Device | Operates with a **separate protective switching device**; Type A (`15–2,000 Hz`) and Type B (`0–2,000 Hz`) | [ATFL51 MRCD](https://www.aretek.net/products/1229832) |
