"""Task 1: Monte Carlo archery simulation (target radius = 1 m).

Backboard : square -1 <= x <= 1, -1 <= y <= 1      (area = 4 m^2)
Target    : circle of radius 1 m centred at (0, 0) (area = pi m^2)

P(hit) = circle area / square area = pi / 4, so pi is about 4 * hits / N.
"""

import csv
import math
import os
import random

SAMPLE_SIZES = [1_000, 10_000, 100_000, 1_000_000]   # 1K, 10K, 100K, 1000K
TARGET_RADIUS = 1.0
SEED = 2018   # fixed seed so the same results appear every time the script runs


def count_hits(n_arrows, radius=TARGET_RADIUS):
    """Shoot n_arrows at the backboard and return how many land on the target."""
    hits = 0
    for _ in range(n_arrows):
        # every point on the backboard is equally likely to be hit
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        # hit if the distance from the centre (0, 0) is at most the radius
        if x * x + y * y <= radius * radius:
            hits += 1
    return hits


def save_csv(filename, header, rows):
    """Save the results into ../results/<filename> (shared results folder)."""
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, filename), "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    random.seed(SEED)
    rows = []
    print(f"{'N':>10} {'Hits':>9} {'Misses':>9} {'P(hit)':>8} {'Est. pi':>9} {'Error':>8}")
    for n in SAMPLE_SIZES:
        hits = count_hits(n)
        misses = n - hits
        p_hit = hits / n
        pi_estimate = 4 * hits / n          # from P(hit) = pi / 4
        error = abs(pi_estimate - math.pi)
        print(f"{n:>10} {hits:>9} {misses:>9} {p_hit:>8.4f} {pi_estimate:>9.5f} {error:>8.5f}")
        rows.append([n, hits, misses, round(p_hit, 6), round(pi_estimate, 6), round(error, 6)])

    print(f"\nTheoretical P(hit) = pi/4 = {math.pi / 4:.4f}")
    print(f"Exact pi           = {math.pi:.5f}")
    save_csv("single_runs_radius1.csv",
             ["N", "Hits", "Misses", "P_hit", "Estimated_pi", "Abs_error"], rows)
    print("Saved results/single_runs_radius1.csv")


if __name__ == "__main__":
    main()
