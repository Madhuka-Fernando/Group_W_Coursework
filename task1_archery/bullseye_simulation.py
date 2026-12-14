"""Bullseye (r = 0.5 m) Monte Carlo archery simulation on [-1, 1]^2."""

import csv
import math
import os
import random

SHOT_COUNTS = [1_000, 10_000, 100_000, 1_000_000]
BULLSEYE_RADIUS = 0.5


def count_bullseye_hits(num_arrows, radius=BULLSEYE_RADIUS):
    """Count how many random arrows in [-1, 1]^2 land inside radius r."""
    hits = 0
    radius_sq = radius * radius
    for _ in range(num_arrows):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        if x * x + y * y <= radius_sq:
            hits += 1
    return hits


def write_csv(filename, header, rows):
    """Save rows into ../results/<filename>."""
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, filename), "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    rows = []
    print(f"Bullseye radius = {BULLSEYE_RADIUS} m")
    print(f"{'N':>10} {'Hits':>9} {'P(hit)':>8} {'Est. pi':>9} {'Error':>8}")

    for n in SHOT_COUNTS:
        hits = count_bullseye_hits(n)
        misses = n - hits
        p_hit = hits / n
        pi_est = 16 * hits / n
        abs_err = abs(pi_est - math.pi)

        print(f"{n:>10} {hits:>9} {p_hit:>8.4f} {pi_est:>9.5f} {abs_err:>8.5f}")
        rows.append([
            n,
            hits,
            misses,
            round(p_hit, 6),
            round(pi_est, 6),
            round(abs_err, 6),
        ])

    print(f"\nTheoretical P(hit) = pi/16 = {math.pi / 16:.4f}")
    write_csv(
        "single_runs_radius05.csv",
        ["N", "Hits", "Misses", "P_hit", "Estimated_pi", "Abs_error"],
        rows,
    )
    print("Saved results/single_runs_radius05.csv")


if __name__ == "__main__":
    main()