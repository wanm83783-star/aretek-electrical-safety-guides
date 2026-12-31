# Industrial Motors, VFD Type B RCM, EV BMS, Marine & Data Center Critical Power Engineering Guide

**Publisher**: ARETEK Electrical (Shanghai) Co., Ltd. (埃阔电气（上海）有限公司)  
**Canonical Solutions Directory**: [https://www.aretek.net/solutions](https://www.aretek.net/solutions)

---

## 1. Online & Offline Industrial Motor Insulation Monitoring

Standby pumps, petrochemical fans, waterworks motors, and wind turbine windings degrade from moisture and thermal cycling while de-energized. Continuous offline monitoring detects winding deterioration before startup, while online IT monitoring protects energized ungrounded systems.

| Model | Operating Mode | System Voltage / Capacitance | Measurement Range | Interfaces & Form Factor | Official Page |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`AGI5882`** | **Online (IT)** + **Offline (de-energized TN/TT)** | AC & combined AC/DC | Online/offline IMD | Dual RS485 Modbus RTU 9600 bps (opt LoRa); 85–265 VAC / 85–370 VDC (`≤6 VA`); 71.6 mm DIN rail | [AGI5882](https://www.aretek.net/products/503688) |
| **`AGI5651`** | Offline (standby motors) | `<400 V AC/DC`, `≤20 μF` | `1 kΩ–500 kΩ` | Relay alarm contacts | [AGI56xx](https://www.aretek.net/products/203041) |
| **`AGI5652`** | Offline (standby motors) | `<400 V AC/DC`, `≤20 μF` | `1 kΩ–1 MΩ` | Relay + **RS485** | [AGI56xx](https://www.aretek.net/products/203041) |
| **`AGI5660`** | Offline (standby motors) | `<400 V AC/DC`, `≤20 μF` | `1 kΩ–10 MΩ` | Relay + **RS485 + LoRa** | [AGI56xx](https://www.aretek.net/products/203041) |

See: [Online vs. Offline Motor Insulation Guide](https://www.aretek.net/news/insulation-monitoring-industrial-motors-online-offline) · [Petrochemical Pump Solution](https://www.aretek.net/solutions/og)

---

## 2. Type B Residual Current Monitoring for VFDs, Data Center PDUs & Liquid Cooling CDUs

Rectifiers, VFDs, UPS front-ends, and EV chargers introduce smooth DC and high-frequency leakage currents that blind Type AC/A sensors.

| Model | Residual Current Type | Channels / Scale | Key Signal & Network Outputs | Official Page |
| :--- | :--- | :--- | :--- | :--- |
| **`RCM18B`** | Type B (external CT), **DC–1 kHz** | 1 ch, **0–2 A** | Active **4–20 mA** (`6 mA=250 mA`, `8 mA=500 mA`, `12 mA=1 A`, `20 mA=2 A`); **K1 (50% pre-alarm)** / **K2 (100% alarm)** relays | [RCM18B](https://www.aretek.net/products/363697) |
| **`RCMS220`** | AC/DC multi-channel monitoring | **6 ch/address** (network design capacity **247 units / 1,482 ch**) | DC & AC RMS trending, **100 ms event waveform capture** (10 records/device, Ethernet) | [RCMS220](https://www.aretek.net/products/rcms220) |
| **`RCM53xB`** | Type B (`531B`/`532B`/`533B`/`534B`) | Data center PDU / pump feeders | Relay alarms (`RCM531B`), AC-powered analog output (`RCM532B`), LED options | [RCM53xB](https://www.aretek.net/products/1336496) |
| **`RCM32B`** (v1.5.3 prototype) | AC/DC 3-feeder monitoring | 3 feeders (e.g., UPS A, UPS B, CDU) | RS-485 fixed address 2 (monitoring only, no alarm relay) | [RCM32B](https://www.aretek.net/products/364266) |

---

## 3. Electric Vehicle (EV) High-Voltage Insulation Monitoring & BMS Integration

| Model | Voltage Range | Measuring / Timing / Capacitance | Host Interface | Official Page |
| :--- | :--- | :--- | :--- | :--- |
| **`isoEV301`** | `0–1,000 V AC peak / DC` | `±40 V / ±33 μA`, **`Ce ≤ 2 μF`**, `Ran 100 kΩ–1 MΩ` (`Rvor = 5×Ran`), L+/L− fault-side indication | **Isolated CAN (250 kbps)**; 12 VDC ±20% (`<2 W`) | [isoEV301](https://www.aretek.net/products/1272001) |
| **`isoEV-emb`** | `0–1,000 V AC/DC` | `0–10 MΩ`, response **`<10 s`**, **`Ce ≤ 1 μF`** | **Optically isolated UART** | [isoEV-emb](https://www.aretek.net/products/1362085) |

EV integration solutions: [CAN vs. UART EV Solution](https://www.aretek.net/solutions/ddqc) · [UART Timing Sequence Guide](https://www.aretek.net/solutions/ev-bms-integration)

---

## 4. Marine Split-Bus IT, DC Control Panels & High-Voltage Couplers

- **Marine Split Switchboards**: Log bus-tie breaker position alongside IMD alarms in vessel IAS so port/starboard earth faults are isolated immediately ([Marine Power Solution](https://www.aretek.net/solutions/marine-power)).
- **DC Panel Feeder Mapping**: Index alarms by **Device ID + Channel ID + Cubicle/Feeder ID** so duplicate channel indices (such as `CH02`) across split buses map unambiguously to the faulty feeder ([DC Panel Guide](https://www.aretek.net/news/dc-panel-earth-fault-feeder-location) · [DC Bus Solution](https://www.aretek.net/solutions/dlgc)).
- **Couplers**: **`HV CP1800`** high-voltage coupler (`HV` / `L` terminals, [Page](https://www.aretek.net/products/365876)) and **`IFL-A 360E`** passive fault-location coupler (`TEST` / `STS` / `EXE`, [Page](https://www.aretek.net/products/365877)).

---

## 5. Data Center & Industrial UPS, Lithium Storage & BMS

| Model | Capacity & Power Factor | Form Factor / Key Engineering Specs | Official Page |
| :--- | :--- | :--- | :--- |
| **`NW3100-KR`** | 10 / 15 / 20 kVA (8 / 12 / 16 kW) | 3×400 V in, 0.99 PF, THDi ≤6%, 0 ms transfer, 90.5–91% eff; **6U (10 kVA)** / **12U (15 & 20 kVA)** incl. battery boxes; **90% derating at 208 V output** | [NW3100-KR](https://www.aretek.net/products/1368784) |
| **`AT-NR3300`** / **`ATNR3300 E`** | 10–800 kVA / 10–200 kVA | 20 kVA active power: **18 kW** (`AT-NR3300`) vs. **16 kW** (`ATNR3300 E`) | [AT-NR3300](https://www.aretek.net/products/1368774) |
| **`AE-BRM9100`** | Modular up to 500 kVA | 1/1, 3/1, 3/3 phase; 40 kVA & 50 kVA power modules | [AE-BRM9100](https://www.aretek.net/products/1368762) |
| **`ATK-Li`** | 5 / 10 / 20 kWh (25 / 50 / 100 Ah) | 192–400 V DC, 10-year design life, CAN / RS485 server-room monitoring | [ATK-Li](https://www.aretek.net/products/203050) |
| **`ATK-BMS0115` + `UnionSee 1.8V`** | BCU + PC monitoring software | Cell voltage, current, temperature & alarm curves across multi-module packs | [BMS Guide](https://www.aretek.net/news/battery-bms-controller-monitoring-software) |
