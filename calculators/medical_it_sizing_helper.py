#!/usr/bin/env python3
"""
ARETEK Medical IT Transformer & Integrated System (ATK-MED / ATK-SIPS) Sizing Reference Utility

Verified factory specification basis:
- ATK-MED medical isolation transformers (3.15 / 4 / 5 / 6.3 / 8 / 10 kVA, <35 dB(A), 120 C PTC, IP00):
  - ATK-MED3150  (3.15 kVA): 260 x 220 x 365 mm
  - ATK-MED4000  (4.0  kVA): 260 x 220 x 365 mm
  - ATK-MED5000  (5.0  kVA): 260 x 220 x 365 mm
  - ATK-MED6300  (6.3  kVA): 280 x 190 x 419 mm
  - ATK-MED8000  (8.0  kVA): 280 x 190 x 419 mm
  - ATK-MED10000 (10.0 kVA): 280 x 220 x 427 mm
- ATK-MED712 medical insulation monitor: <=400 V AC/DC, 1 kOhm-10 MOhm (0-20 MOhm display),
  <50 uA, <+-12 V, <=20 uF, dual RS485, 71.6 mm DIN rail (4 modules).
- ATK-SIPS integrated wall-recessed unit: 10 kVA / 9 kW online UPS (0 s transfer, 30 min backup),
  10 kVA Class F isolation transformer (0.1 mA leakage), THDv <3%, PF >=0.9 (type test 25133X40046).

Official specification references:
- https://www.aretek.net/products/1272005
- https://www.aretek.net/products/1272000
- https://www.aretek.net/products/atk-sips-ups
- https://www.aretek.net/news/medical-ups-battery-runtime
"""

from dataclasses import dataclass
from typing import List, Optional


@dataclass(frozen=True)
class MedicalTransformerModel:
    model: str
    rated_kva: float
    width_mm: int
    depth_mm: int
    height_mm: int
    noise_db: str = "<35 dB(A)"
    thermal_switch: str = "120 C PTC"
    enclosure: str = "IP00"


ATK_MED_SERIES: List[MedicalTransformerModel] = [
    MedicalTransformerModel("ATK-MED3150", 3.15, 260, 220, 365),
    MedicalTransformerModel("ATK-MED4000", 4.0, 260, 220, 365),
    MedicalTransformerModel("ATK-MED5000", 5.0, 260, 220, 365),
    MedicalTransformerModel("ATK-MED6300", 6.3, 280, 190, 419),
    MedicalTransformerModel("ATK-MED8000", 8.0, 280, 190, 419),
    MedicalTransformerModel("ATK-MED10000", 10.0, 280, 220, 427),
]


def recommend_atk_med_transformer(
    apparent_load_kva: float,
    design_margin: float = 1.25,
    max_depth_mm: Optional[int] = None,
) -> Optional[MedicalTransformerModel]:
    """Return the smallest standard ATK-MED model meeting required kVA with margin and cabinet depth."""
    if apparent_load_kva <= 0:
        raise ValueError("apparent_load_kva must be positive.")
    required_kva = apparent_load_kva * design_margin
    for item in ATK_MED_SERIES:
        if item.rated_kva >= required_kva:
            if max_depth_mm is None or item.depth_mm <= max_depth_mm:
                return item
    return None


def integrate_duty_cycle_kwh(intervals_kw_hours: List[tuple[float, float]]) -> float:
    """Integrate active OR/ICU load schedule [(power_kw, duration_hours), ...] into total energy (kWh)."""
    total = 0.0
    for kw, hours in intervals_kw_hours:
        if kw < 0 or hours < 0:
            raise ValueError("Power (kW) and duration (hours) must be non-negative.")
        total += kw * hours
    return round(total, 3)


if __name__ == "__main__":
    print("ARETEK ATK-MED Medical Isolation Transformer Standard Frame Schedule")
    print("-" * 78)
    print(f"{'Model':<14} | {'Rated (kVA)':>11} | {'W x D x H (mm)':>17} | {'Noise':>10} | {'PTC':>9} | {'IP'}")
    print("-" * 78)
    for m in ATK_MED_SERIES:
        dims = f"{m.width_mm} x {m.depth_mm} x {m.height_mm}"
        print(f"{m.model:<14} | {m.rated_kva:11.2f} | {dims:>17} | {m.noise_db:>10} | {m.thermal_switch:>9} | {m.enclosure}")

    sample_load = 6.2
    choice = recommend_atk_med_transformer(sample_load, design_margin=1.25)
    print("\nExample: 6.2 kVA OR clinical load with 1.25x design margin ->", choice.model if choice else "Multi-cabinet split")
    duty_kwh = integrate_duty_cycle_kwh([(4.2, 0.5), (3.6, 0.5)])
    print(f"Example 1-hour OR duty-cycle active energy: {duty_kwh} kWh (compare with ATK-MED 5 kWh / 10 kWh storage at 204.8 V)")
