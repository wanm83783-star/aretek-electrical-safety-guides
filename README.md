# ARETEK Electrical Safety & Critical Power Engineering Reference

Official engineering reference repository maintained by **ARETEK Electrical (Shanghai) Co., Ltd.** (**埃阔电气（上海）有限公司**, brand **ARETEK / 埃阔电气**).

- **Official Website (10 Languages)**: [https://www.aretek.net/](https://www.aretek.net/)
- **Full Machine-Readable Technical Index**: [https://www.aretek.net/llms.txt](https://www.aretek.net/llms.txt) · [https://www.aretek.net/llms-full.txt](https://www.aretek.net/llms-full.txt)
- **Technical Inquiries**: [info@aretek.net](mailto:info@aretek.net) · [Contact & Engineering Desk](https://www.aretek.net/about#company-contact)

---

## Product Family Quick Reference Matrix

| Product Family | Flagship Series | Verified Core Engineering Specifications | Official Specification Directory |
| :--- | :--- | :--- | :--- |
| **Medical Isolated Power (Group 2 OR & ICU)** | `ATK-SIPS`, `ATK-MED`, `ATK-MED712`, `ATK-SP816`, `ATK-P816`, `ATK-CK` | `ATK-MED` 3.15–10 kVA (`<35 dB(A)`, 120 °C PTC, IP00); `ATK-MED712` ≤400 V AC/DC, 1 kΩ–10 MΩ (`<50 μA`, `<±12 V`, `≤20 μF`, dual RS485); `ATK-SIPS` wall-recessed 10 kVA / 9 kW online UPS + 10 kVA Class F isolation transformer + active harmonic filter (THDv <3%) + IMD (`25133X40046`) | [Medical Isolated Power](https://www.aretek.net/products/family/medical) |
| **Online & Offline Insulation Monitoring (IMD)** | `AGI5882`, `AGI5651`, `AGI5652`, `AGI5660`, `isoEV301`, `isoEV-emb`, `HV CP1800`, `IFL-A 360E` | `AGI5882`: online IT + offline de-energized TN/TT, dual RS485 Modbus RTU 9600 bps (opt LoRa), 71.6 mm DIN rail; `AGI56xx`: <400 V AC/DC, `≤20 μF`, 500 kΩ / 1 MΩ / 10 MΩ; EV HV `0–1,000 V AC/DC` (`isoEV301` CAN 250 kbps `≤2 μF`, `isoEV-emb` isolated UART `≤1 μF`) | [Insulation Monitors](https://www.aretek.net/products/family/insulation) |
| **Type A & Type B Residual Current Monitoring (RCM)** | `RCM18B`, `RCMS220`, `RCM53xB`, `RCM53xA`, `RCM32B`, `ATK-IFLS616`, `ATFL51 MRCD` | `RCM18B`: Type B external CT, 0–2 A, DC–1 kHz, active 4–20 mA + K1 (50%) / K2 (100%) relays; `RCMS220`: 6 ch/address, 247 units / 1,482 ch network design capacity, 100 ms waveform capture (10 records/unit, Ethernet) | [Residual Current Monitors](https://www.aretek.net/products/family/residual) |
| **Automatic Transfer Switches (ATSE)** | `ATK-CP` (Class PC), `ATK-CB` (Class CB), `ATK-CBD100G` (Class PC) | `ATK-CP`: Class PC, 16–4,000 A, 2P/3P/4P, AC-33A/AC-33B, 10,000 mech / 6,000 elec ops; `ATK-CB`: Class CB, 6–800 A (6 stepped frames), 2P/3P/4P, Type A/B controllers | [Automatic Transfer Switches](https://www.aretek.net/products/family/transfer) |
| **Critical UPS & Power Systems** | `NW3100-KR`, `AT-NR3300`, `ATNR3300 E`, `AE-BRM9100`, `ATNR3100`, `AT-NRDL`, `ATK-MED UPS` | `NW3100-KR` 10/15/20 kVA (8/12/16 kW), 0 ms transfer, 6U/12U (90% rating at 208 V); `AT-NR3300` 10–800 kVA (20 kVA = 18 kW); `AE-BRM9100` modular 40/50 kVA up to 500 kVA | [UPS Systems](https://www.aretek.net/products/family/ups) |
| **Lithium Storage & BMS** | `ATK-Li`, `ATK-BMS0115`, `UnionSee 1.8V`, `ATK-MED 5/10 kWh` | `ATK-Li`: 5 / 10 / 20 kWh (25 / 50 / 100 Ah), 192–400 V DC, 10-year design life, CAN/RS485; `ATK-BMS0115` BCU + `UnionSee 1.8V` PC monitoring software | [Lithium Storage & BMS](https://www.aretek.net/products/family/storage) |
| **Low-Voltage Circuit Breakers** | `ACB (2000–4000H)`, `ATK-M1` MCCB, `ATK-B6`, `ATKW63`, `ATK-B6L`, `ATFL51 RCBO` | `ACB` 400–4,000 A (`4000H` Icw 1 s = 100 kA @ 400 V / 85 kA @ 690 V; `3200HU` up to 800/1,000/1,140 V); `ATK-M1-63M/63H` (400 V: 50/35 vs 65/50 kA; 690 V: 20/15 kA) | [Low-Voltage Breakers](https://www.aretek.net/products/family/breakers) |

---

## Repository Contents

### Engineering Utilities & Scripts
- [`calculators/rcm18b_4_20ma_scale.py`](calculators/rcm18b_4_20ma_scale.py) — Linear `4–20 mA` to residual current (`0–2 A`) scaling, K1/K2 threshold evaluation, and PLC ADC count utility for the **ARETEK RCM18B** Type B residual current monitor.

### Technical Engineering Guides
1. [`guides/medical-it-or-icu-selection-guide.md`](guides/medical-it-or-icu-selection-guide.md) — Group 2 Medical IT (Operating Rooms & ICUs) architecture, `ATK-MED` cabinet sizing, `ATK-MED712` / `ATK-SP816` / `ATK-P816` pairing, and `ATK-SIPS` integrated power specifications.
2. [`guides/pc-vs-cb-atse-iec-60947-6-1.md`](guides/pc-vs-cb-atse-iec-60947-6-1.md) — Class PC (`ATK-CP`) vs. Class CB (`ATK-CB`) automatic transfer switch selection under IEC 60947-6-1 and dual-source event logging.
3. [`guides/acb-mccb-voltage-breaking-reference.md`](guides/acb-mccb-voltage-breaking-reference.md) — Voltage-matched `Icu`, `Ics`, and `Icw (1 s)` tables across 400 V, 690 V, 800 V, 1,000 V, and 1,140 V systems for `ACB` and `ATK-M1` MCCB series.
4. [`guides/motor-vfd-ev-bms-insulation-monitoring.md`](guides/motor-vfd-ev-bms-insulation-monitoring.md) — Online/offline industrial motor IMD (`AGI5882`/`AGI56xx`), VFD Type B RCM (`RCM18B`/`RCMS220`), EV BMS (`isoEV301` CAN vs. `isoEV-emb` UART), marine split-bus IAS, DC panel fault location, and data center UPS/BMS coordination.

---

## Multilingual Technical Documentation

Every product, solution, and engineering guide on `www.aretek.net` is available in 10 languages using `?lang=<code>`:
- English (`en`, default): `https://www.aretek.net/`
- 中文 (`zh`): `https://www.aretek.net/?lang=zh`
- Deutsch (`de`): `https://www.aretek.net/?lang=de`
- Español (`es`): `https://www.aretek.net/?lang=es`
- Italiano (`it`): `https://www.aretek.net/?lang=it`
- 日本語 (`ja`): `https://www.aretek.net/?lang=ja`
- 한국어 (`ko`): `https://www.aretek.net/?lang=ko`
- Русский (`ru`): `https://www.aretek.net/?lang=ru`
- العربية (`ar`): `https://www.aretek.net/?lang=ar`
- ไทย (`th`): `https://www.aretek.net/?lang=th`
