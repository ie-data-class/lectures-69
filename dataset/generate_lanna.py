"""Generate the Lanna Caps Co. (fictional) teaching data. Fixed seed, reproducible.

    python dataset/generate_lanna.py [output_folder]

Writes shift_log.csv, machine_profiles.csv and demand_daily.csv.
Design: _notes/course_design_v3.md, Section 3.2. Verify with check_lanna.py.
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 2569


def make_shift_log(rng, n_machines=40, n_days=180):
    """One row per machine x shift. Targets: scrap_kg, failure_next_shift."""
    n = n_days * 3
    dates = pd.date_range("2025-01-01", periods=n_days).repeat(3)
    shifts = np.tile(["A", "B", "C"], n_days)
    parts = []
    for m in range(1, n_machines + 1):
        model = rng.choice(["MX-100", "MX-200", "HT-50"], p=[0.4, 0.35, 0.25])
        age = rng.uniform(1, 12) + np.arange(n) / 3 / 365
        temp = (222 + rng.normal(0, 3) + 3 * (model == "HT-50")
                + 2 * (shifts == "B") + rng.normal(0, 5, n))
        pressure = 90 + rng.normal(0, 4) + rng.normal(0, 3, n)

        # Hidden mold condition: drifts slowly and is never recorded.
        mold = rng.normal(0, 2) + np.cumsum(rng.normal(0.012, 0.22, n))

        vibration, failure = np.empty(n), np.zeros(n, dtype=int)
        wear = rng.uniform(0, 1)
        for t in range(n):
            vibration[t] = 2.5 + 2.2 * wear + rng.normal(0, 0.45)
            # Dangerous only when vibration AND temperature are both high.
            both_high = vibration[t] > 4.2 and temp[t] > 226
            p = 0.004 + 0.35 * both_high
            failure[t] = rng.random() < p
            wear = 0.0 if failure[t] or wear > 1.5 else wear + rng.uniform(0, 0.05)

        cycle = 12 + 1.5 * (model == "MX-100") + 0.15 * vibration + rng.normal(0, 0.4, n)
        energy = 180 + 1.1 * (temp - 220) + 25 * (model == "HT-50") + rng.normal(0, 6, n)
        scrap = (14 + mold + 1.2 * (vibration - 3) + 0.03 * (temp - 222) ** 2
                 + 0.15 * (pressure - 90) + rng.normal(0, 1.5, n))

        # Filled in later by the repair team, so it reveals the failure (leaky).
        minor = (rng.random(n) < 0.01) * rng.uniform(5, 20, n)
        repair = np.where(failure == 1, rng.uniform(30, 240, n), minor)

        parts.append(pd.DataFrame({
            "date": dates, "shift": shifts, "machine_id": f"IM-{m:02d}", "model": model,
            "machine_age": age.round(3), "barrel_temp": temp.round(1),
            "inj_pressure": pressure.round(1), "vibration": vibration.round(2),
            "cycle_time": cycle.round(2), "energy_kwh": energy.round(1),
            "repair_minutes": repair.round(0).astype(int),
            "scrap_kg": scrap.clip(0).round(1), "failure_next_shift": failure,
        }))
    df = pd.concat(parts, ignore_index=True)
    df.loc[rng.random(len(df)) < 0.03, "vibration"] = np.nan
    df.loc[rng.random(len(df)) < 0.01, "barrel_temp"] = -999.0
    return df.sort_values(["date", "shift", "machine_id"], ignore_index=True)


def make_machine_profiles(rng):
    """One row per machine. Two tight groups close together, two loose groups, odd machines."""
    # Columns: vibration, cycle_time, energy_per_shot, downtime_pct (standard units)
    groups = [
        (90, [-1.0, -1.0, -0.8, -0.8], 0.10),
        (80, [-0.4, -0.5, -0.8, -0.8], 0.10),
        (70, [1.3, 0.2, 1.2, 0.3], 0.33),
        (50, [0.3, 1.9, 0.0, 1.9], 0.33),
    ]
    z = np.vstack([rng.normal(c, s, (n, 4)) for n, c, s in groups])
    odd = np.array([[4, -1, 3, 4], [-2, 4, 3, -1], [3.5, 3.5, -2, 0], [0, -2.5, 3.5, 3],
                    [4, 1, -2, 3.5], [-2.5, 1.5, 2.5, 4], [1, 4.5, 3.5, 1], [3, -2.5, 0, -2]], float)
    z = np.vstack([z, odd])
    df = pd.DataFrame({
        "avg_temp": (222 + rng.normal(0, 6, len(z))).round(1),  # unrelated to the groups
        "avg_vibration": (3.5 + 0.6 * z[:, 0]).round(3),
        "avg_cycle_time": (13 + 1.0 * z[:, 1]).round(3),
        "energy_per_shot": (0.12 + 0.02 * z[:, 2]).round(5),
        "downtime_pct": (6 + 1.6 * z[:, 3]).clip(0).round(3),
    }).sample(frac=1, random_state=SEED).reset_index(drop=True)
    df.insert(0, "machine_id", [f"M{i:03d}" for i in range(1, len(df) + 1)])
    return df


def make_demand(rng):
    """One row per product x day, 2023-2025."""
    dates = pd.date_range("2023-01-01", "2025-12-31")
    t = np.arange(len(dates))
    md = dates.strftime("%m-%d")
    holiday = md.isin(["01-01", "01-02", "04-13", "04-14", "04-15", "12-31"]).astype(int)
    week = np.array([1.10, 1.05, 1.0, 1.05, 1.20, 0.85, 0.60])[dates.day_of_week]
    hot_season = np.cos(2 * np.pi * (dates.day_of_year.to_numpy() - 105) / 365.25)
    # product: (base units, growth over 3 years, yearly swing)
    products = {"P1": (1000, 0.10, 0.20), "P2": (600, 0.0, 0.10), "P3": (300, -0.15, 0.25),
                "P4": (450, 0.05, 0.15), "P5": (200, 3.0, 0.10)}
    parts = []
    for pid, (base, growth, swing) in products.items():
        promo = np.zeros(len(t), dtype=int)
        for start in rng.choice(len(t) - 5, 24, replace=False):
            promo[start:start + 5] = 1
        ar = np.zeros(len(t))
        for i in range(1, len(t)):
            ar[i] = 0.7 * ar[i - 1] + rng.normal(0, 0.05)
        mean = (base * (1 + growth * t / len(t)) * week * (1 + swing * hot_season)
                * (1 + 0.35 * promo) * (1 - 0.6 * holiday) * np.exp(ar))
        parts.append(pd.DataFrame({"date": dates, "product_id": pid,
                                   "units": rng.poisson(mean), "promo": promo,
                                   "holiday": holiday}))
    return pd.concat(parts, ignore_index=True)


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
    # Independent streams: changing one table does not change the others.
    streams = [np.random.default_rng(s) for s in np.random.SeedSequence(SEED).spawn(3)]
    makers = {"shift_log": make_shift_log, "machine_profiles": make_machine_profiles,
              "demand_daily": make_demand}
    for (name, make), rng in zip(makers.items(), streams):
        df = make(rng)
        df.to_csv(out / f"{name}.csv", index=False, lineterminator="\n")
        print(f"{name}.csv: {df.shape[0]:,} rows x {df.shape[1]} columns")
