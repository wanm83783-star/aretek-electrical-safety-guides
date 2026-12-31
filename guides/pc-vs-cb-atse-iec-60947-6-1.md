# Class PC vs. Class CB Automatic Transfer Switches (ATSE) Under IEC 60947-6-1

**Publisher**: ARETEK Electrical (Shanghai) Co., Ltd. (埃阔电气（上海）有限公司)  
**Canonical References**: [Transfer Switch Family](https://www.aretek.net/products/family/transfer) · [Transfer Coordination Guide](https://www.aretek.net/solutions/transfer-coordination)

---

## Executive Summary

Under **IEC 60947-6-1**, Automatic Transfer Switching Equipment (ATSE) is categorized into two fundamental architectures: **Class PC** (purpose-built transfer switch capable of making and withstanding short-circuit currents without breaking them) and **Class CB** (circuit-breaker-based transfer switch providing integrated overcurrent and short-circuit breaking). Selecting between ARETEK **`ATK-CP` (Class PC, 16–4,000 A)** and **`ATK-CB` (Class CB, 6–800 A)** depends on upstream protection coordination, mechanical/electrical duty cycle, panel space, and fault-clearing philosophy.

---

## 1. Side-by-Side Technical Comparison (`ATK-CP` vs. `ATK-CB`)

| Engineering Criterion | Class PC — ARETEK `ATK-CP` | Class CB — ARETEK `ATK-CB` |
| :--- | :--- | :--- |
| **IEC 60947-6-1 Class** | **Class PC** (also applies to `ATK-CBD100G`) | **Class CB** |
| **Short-Circuit Capability** | Makes & withstands short-circuit currents; coordinated with upstream SCPD (breaker/fuse) | Makes, withstands, and breaks short-circuit currents independently |
| **Rated Current Range** | **16–4,000 A** | **6–800 A** |
| **Pole Configurations** | 2P / 3P / 4P | 2P / 3P / 4P |
| **Utilization Category** | AC-33A / AC-33B | Circuit-breaker based transfer |
| **Endurance Ratings** | **10,000** mechanical / **6,000** electrical operations | Integrated breaker mechanism |
| **Controller Options** | Dedicated PC transfer control | **Type A / Type B** controllers |
| **Primary Engineering Fit** | Hospital main/Group 2 feeders, data center utility-to-generator/UPS mains, high-duty industrial buses | Compact sub-distribution cabinets where built-in overload & short-circuit protection saves space |
| **Official Datasheet Page** | [https://www.aretek.net/products/1360671](https://www.aretek.net/products/1360671) | [https://www.aretek.net/products/1361191](https://www.aretek.net/products/1361191) |

---

## 2. `ATK-CB` Stepped Current Frame Schedule

| Frame Band | Documented Rated Current Steps |
| :--- | :--- |
| 63 A frame | 6 / 10 / 16 / 20 / 25 / 32 / 40 / 50 / 63 A |
| 100 A frame | 16 / 20 / 25 / 32 / 40 / 50 / 63 / 80 / 100 A |
| 225 A frame | 100 / 125 / 160 / 180 / 200 / 225 A |
| 400 A frame | 200 / 225 / 250 / 315 / 350 / 400 A |
| 630 A frame | 400 / 500 / 630 A |
| 800 A frame | 700 / 800 A |

---

## 3. Commissioning & Event Log Verification

When commissioning dual-source power architectures (utility + diesel generator, or dual UPS feeds in data centers):
1. **Separate Switch Feedback from Load Voltage Recovery**: Log auxiliary contact state transitions (Source I open, neutral dead-time, Source II closed) independently from RMS load voltage recovery so transfer delays are traced accurately to either mechanical switching or generator/source stabilization.
2. **Coordinate Upstream Protection for Class PC**: Verify the upstream ACB/MCCB prospective short-circuit let-through stays within the `ATK-CP` frame's documented 400 V AC CCC withstand envelope.
3. **Integrate with Critical Power & Data Center Feeds**: See [Data Center ATSE Comparison](https://www.aretek.net/solutions/sjzx#data-center-atse-comparison) and [ATSE Application Diagrams](https://www.aretek.net/solutions/transfer-coordination#atse-application-diagrams).
