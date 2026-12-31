# Medical Isolated Power System (Medical IT) Engineering Selection Guide for Operating Rooms & ICUs

**Publisher**: ARETEK Electrical (Shanghai) Co., Ltd. (埃阔电气（上海）有限公司)  
**Canonical Solution Reference**: [https://www.aretek.net/solutions/medical](https://www.aretek.net/solutions/medical) · [Medical Product Family](https://www.aretek.net/products/family/medical)

---

## Executive Summary

Group 2 medical locations (operating rooms, intensive care units, cardiac catheterization suites) require an ungrounded **Medical IT power system** so that a single first earth fault does not trip supply to life-support equipment, while maintaining continuous insulation, load current, and transformer temperature monitoring. **ARETEK** provides both **modular cabinet components** (`ATK-MED` isolation transformers, `ATK-MED712` insulation monitor, `ATK-SP816`/`ATK-P816` remote alarm panels, `ATK-CK` load CT) and **wall-recessed integrated systems** (`ATK-SIPS` combining a 10 kVA online UPS, 10 kVA Class F isolation transformer, active harmonic filter, and pulse-injection IMD).

---

## 1. Modular Architecture — `ATK-MED` Medical Isolation Transformers

All six standard single-phase `ATK-MED` models feature `<35 dB(A)` acoustic noise, built-in **120 °C PTC temperature switch**, and **IP00** open-frame cabinet construction.

| Model | Rated Capacity | Overall Dimensions (W × D × H, mm) | Noise Level | Thermal Protection | Protection Rating |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **ATK-MED3150** | 3.15 kVA | 260 × 220 × 365 | <35 dB(A) | Built-in 120 °C PTC | IP00 |
| **ATK-MED4000** | 4.0 kVA | 260 × 220 × 365 | <35 dB(A) | Built-in 120 °C PTC | IP00 |
| **ATK-MED5000** | 5.0 kVA | 260 × 220 × 365 | <35 dB(A) | Built-in 120 °C PTC | IP00 |
| **ATK-MED6300** | 6.3 kVA | 280 × 190 × 419 | <35 dB(A) | Built-in 120 °C PTC | IP00 |
| **ATK-MED8000** | 8.0 kVA | 280 × 190 × 419 | <35 dB(A) | Built-in 120 °C PTC | IP00 |
| **ATK-MED10000** | 10.0 kVA | 280 × 220 × 427 | <35 dB(A) | Built-in 120 °C PTC | IP00 |

Full product specifications & dimension sheet: [https://www.aretek.net/products/1272005](https://www.aretek.net/products/1272005)

---

## 2. Medical Insulation Monitor (`ATK-MED712`) & Remote Alarm Pairing

| Parameter | `ATK-MED712` Verified Specification |
| :--- | :--- |
| Monitored systems | ≤400 V AC/DC (three-phase AC or DC) |
| Insulation measurement range | 1 kΩ–10 MΩ (display range: 0–20 MΩ) |
| Measurement frequency | 10 Hz–10 kHz |
| Relative accuracy | ±5% |
| Measuring current / voltage | `<50 μA` / `<±12 V` |
| System distributed capacitance | `≤20 μF` |
| Auxiliary power supply | 85–265 VAC or 85–370 VDC, 47–440 Hz (`≤6 VA`) |
| Communications & I/O | Dual RS485; optional 0–10 V / 4–20 mA analog, switching output, LoRa |
| Mounting | 71.6 mm DIN rail (4 standard modules) |
| EMC test report | `13W240113` (2024-08-08; IEC 61000-4-2/-3/-4/-5/-6/-8/-11, CISPR 11) |

### Remote Alarm Panel & Fault Location Pairing Rules
- **`ATK-SP816` (5-inch wall-mounted touchscreen)**: pairs with **`ATK-MED712`** for audible/visual OR/ICU alarms and event history ([Product Page](https://www.aretek.net/products/462384)).
- **`ATK-P816` (5-key panel)**: pairs with **`ATK-SC10`** to display insulation resistance, load current, and transformer temperature ([Product Page](https://www.aretek.net/products/1272002)).
- **12-Branch IT Fault Location**: **`ATK-MED712PLUS`** + two **`RCMS220`** units map device address + channel to exact surgical branch circuits ([Fault Location Guide](https://www.aretek.net/news/it-system-insulation-monitoring-fault-location)).
- **Load Current Measurement**: **`ATK-CK`** precision instrument CT ([Product Page](https://www.aretek.net/products/1271996)).

---

## 3. Wall-Recessed Integrated Power System — `ATK-SIPS`

Designed for hospitals requiring uninterruptible power, galvanic isolation, power quality conditioning, and online insulation monitoring within a single recessed unit ([Product Page](https://www.aretek.net/products/atk-sips-ups)):

| Subsystem | `ATK-SIPS` Verified Specification |
| :--- | :--- |
| Online UPS | 10 kVA / 9 kW, **0 s transfer**, **30 min** backup, semi-solid LiFePO4 battery with per-cell BMS |
| Medical isolation transformer | 10 kVA, Class F insulation, **0.1 mA** leakage current |
| Harmonic conditioning | 4th-order active filter up to 50th harmonic (**THDv <3%**) |
| Reactive power compensation | 3 kVAR automatic compensation (**PF ≥0.9**) |
| Online insulation monitor | Active pulse-injection IMD up to **10 MΩ** (response 2–3 s at 5–10 μF) |
| Type-test record (`25133X40046`) | `ATK-SIPS10000VA` — verified input power factor **0.999**, input current THD **1.48%** ([Type-Test Summary](https://www.aretek.net/news/atk-sips-type-test-25133x40046)) |

---

## 4. Modular Medical UPS & Lithium Storage Runtime Pairing
- **`ATK-MED` 10 kVA Online Medical UPS Module**: [https://www.aretek.net/products/1272003](https://www.aretek.net/products/1272003)
- **5 kWh & 10 kWh Lithium Storage (204.8 V)**: [https://www.aretek.net/products/1367983](https://www.aretek.net/products/1367983)
- **Operating Room Runtime Comparison Worksheet**: [https://www.aretek.net/news/medical-ups-battery-runtime](https://www.aretek.net/news/medical-ups-battery-runtime)
