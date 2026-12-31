#!/usr/bin/env python3
"""
ARETEK RCM18B Type B Residual Current Monitor — 4–20 mA Engineering Scaling Utility

Verified factory specification basis (ARETEK RCM18B):
- Residual current type: Type B (AC + pulsating DC + smooth DC) with external CT
- Measurement range: 0–2 A (0–2,000 mA)
- Frequency bandwidth: DC–1 kHz
- Active analog output: 4–20 mA linear current loop
  - 4.0 mA  ->    0 mA (0.00 A)
  - 6.0 mA  ->  250 mA (0.25 A)
  - 8.0 mA  ->  500 mA (0.50 A)
  - 12.0 mA -> 1000 mA (1.00 A)
  - 20.0 mA -> 2000 mA (2.00 A)
- Alarm relay thresholds:
  - K1 (pre-alarm): 50% of alarm setpoint
  - K2 (alarm):    100% of alarm setpoint

Official specification page:
https://www.aretek.net/products/363697
Industrial 4–20 mA & Modbus signal engineering guide:
https://www.aretek.net/solutions/xhbs
"""

from dataclasses import dataclass

LOOP_MIN_MA = 4.0
LOOP_MAX_MA = 20.0
RESIDUAL_MAX_MA = 2000.0  # 2.0 A full-scale range


@dataclass(frozen=True)
class Rcm18bReading:
    loop_ma: float
    residual_ma: float
    residual_a: float
    percent_of_scale: float
    k1_prealarm_active: bool
    k2_alarm_active: bool
    loop_status: str


def loop_ma_to_residual_ma(loop_ma: float) -> float:
    """Convert an active 4–20 mA RCM18B analog output signal to residual current in mA."""
    if loop_ma < 3.6:
        raise ValueError(f"Loop current {loop_ma:.3f} mA is below 3.6 mA (possible open loop / wire break).")
    if loop_ma > 20.8:
        raise ValueError(f"Loop current {loop_ma:.3f} mA exceeds 20.8 mA (over-range or loop fault).")
    clamped = max(LOOP_MIN_MA, min(LOOP_MAX_MA, loop_ma))
    return ((clamped - LOOP_MIN_MA) / (LOOP_MAX_MA - LOOP_MIN_MA)) * RESIDUAL_MAX_MA


def residual_ma_to_loop_ma(residual_ma: float) -> float:
    """Convert a measured residual current (0–2000 mA) to expected RCM18B loop current (4–20 mA)."""
    if not (0.0 <= residual_ma <= RESIDUAL_MAX_MA):
        raise ValueError(f"Residual current {residual_ma} mA is outside RCM18B 0–2000 mA range.")
    return LOOP_MIN_MA + (residual_ma / RESIDUAL_MAX_MA) * (LOOP_MAX_MA - LOOP_MIN_MA)


def evaluate_reading(loop_ma: float, alarm_setpoint_ma: float = 300.0) -> Rcm18bReading:
    """Evaluate RCM18B residual current and K1 (50%) / K2 (100%) alarm states."""
    if alarm_setpoint_ma <= 0 or alarm_setpoint_ma > RESIDUAL_MAX_MA:
        raise ValueError("alarm_setpoint_ma must be within (0, 2000] mA.")
    if loop_ma < 3.6:
        return Rcm18bReading(loop_ma, 0.0, 0.0, 0.0, False, False, "FAULT_OPEN_LOOP")
    if loop_ma > 20.5:
        return Rcm18bReading(loop_ma, RESIDUAL_MAX_MA, 2.0, 100.0, True, True, "OVER_RANGE")

    res_ma = loop_ma_to_residual_ma(loop_ma)
    k1_threshold = 0.5 * alarm_setpoint_ma
    return Rcm18bReading(
        loop_ma=round(loop_ma, 3),
        residual_ma=round(res_ma, 2),
        residual_a=round(res_ma / 1000.0, 4),
        percent_of_scale=round((res_ma / RESIDUAL_MAX_MA) * 100.0, 2),
        k1_prealarm_active=res_ma >= k1_threshold,
        k2_alarm_active=res_ma >= alarm_setpoint_ma,
        loop_status="OK",
    )


def plc_counts_to_residual_ma(counts: int, min_counts: int = 0, max_counts: int = 27648) -> float:
    """Convert raw PLC analog input counts (default Siemens 4–20 mA: 0–27648) to residual current (mA)."""
    if max_counts <= min_counts:
        raise ValueError("max_counts must be greater than min_counts.")
    ratio = max(0.0, min(1.0, (counts - min_counts) / (max_counts - min_counts)))
    return round(ratio * RESIDUAL_MAX_MA, 2)


if __name__ == "__main__":
    print("ARETEK RCM18B 4–20 mA Reference Calibration Points (0–2 A, DC–1 kHz)")
    print("-" * 74)
    print(f"{'Loop (mA)':>10} | {'Residual (mA)':>14} | {'Residual (A)':>12} | {'Scale (%)':>10} | {'K1/K2 @ 300 mA'}")
    print("-" * 74)
    for sample_ma in (4.0, 5.2, 6.0, 8.0, 12.0, 20.0):
        r = evaluate_reading(sample_ma, alarm_setpoint_ma=300.0)
        relays = f"K1={'ON' if r.k1_prealarm_active else 'OFF'}, K2={'ON' if r.k2_alarm_active else 'OFF'}"
        print(f"{r.loop_ma:10.2f} | {r.residual_ma:14.2f} | {r.residual_a:12.4f} | {r.percent_of_scale:10.2f} | {relays}")
