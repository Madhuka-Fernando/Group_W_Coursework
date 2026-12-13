"""Compare SD of pi estimates for r = 1.0 m vs r = 0.5 m bullseye."""

import csv
import math
import os
import random
import statistics

SHOT_COUNTS = [1_000, 10_000, 100_000, 1_000_000]
REPEATS = 30
SAVED_RUNS = 10


def estimate_pi_for_radius(num_arrows, radius):
    """Estimate pi using (4 / r^2) * (hits / N)."""
    hits = 0
    radius_sq = radius * radius
    for _ in range(num_arrows):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        if x * x + y * y <= radius_sq:
            hits += 1
    return 4 * hits / (num_arrows * radius_sq)


def write_csv(filename, header, rows):
    """Save rows into ../results/<filename>."""
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, filename), "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    csv_rows = []
    print(f"{'N':>10} {'SD r=1':>9} {'SD r=0.5':>9} {'Ratio':>7}")

    for n in SHOT_COUNTS:
        full_vals = [estimate_pi_for_radius(n, 1.0) for _ in range(REPEATS)]
        bull_vals = [estimate_pi_for_radius(n, 0.5) for _ in range(REPEATS)]

        sd_full = statistics.stdev(full_vals)
        sd_bull = statistics.stdev(bull_vals)
        ratio = sd_bull / sd_full

        print(f"{n:>10} {sd_full:>9.5f} {sd_bull:>9.5f} {ratio:>7.2f}")
        csv_rows.append([n] + [round(v, 5) for v in bull_vals[:SAVED_RUNS]])

    theory_ratio = 6.3558 / math.sqrt(math.pi * (4 - math.pi))
    print(f"\nTheoretical ratio = {theory_ratio:.2f} (bullseye is ~3.9x noisier)")

    header = ["N"] + [f"Run{i}" for i in range(1, SAVED_RUNS + 1)]
    write_csv("bullseye_repeats.csv", header, csv_rows)
    print("Saved results/bullseye_repeats.csv")


if __name__ == "__main__":
    main()