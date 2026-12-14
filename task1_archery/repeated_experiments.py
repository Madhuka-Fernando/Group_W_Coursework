"""Task 1: Repeat the radius 1 m archery experiment 10 times per N."""
import csv
import math
import os
import random
import statistics
from collections import Counter

SAMPLE_SIZES = [1_000, 10_000, 100_000, 1_000_000]
REPEATS = 10
MODE_DECIMALS = 2


def estimate_pi(n_arrows):
    """Run one archery experiment and return 4 * hits / N."""
    hits = 0
    for _ in range(n_arrows):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        if x * x + y * y <= 1:
            hits += 1
    return 4 * hits / n_arrows


def mode_of_rounded(values, decimals=MODE_DECIMALS):
    """Return the most frequent rounded value(s), or None if no value repeats."""
    counts = Counter(round(v, decimals) for v in values)
    top = max(counts.values())
    if top == 1:
        return None
    return sorted(v for v, c in counts.items() if c == top)


def save_csv(filename, header, rows):
    """Save results into ../results/<filename>."""
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, filename), "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    csv_rows = []
    for n in SAMPLE_SIZES:
        estimates = [estimate_pi(n) for _ in range(REPEATS)]
        mean = statistics.mean(estimates)
        modes = mode_of_rounded(estimates)
        if modes is None:
            mode_text = "no repeated value"
        else:
            mode_text = " / ".join(f"{m:.2f}" for m in modes)

        print(f"\nN = {n}")
        for run, value in enumerate(estimates, start=1):
            print(f"  Run {run:>2}: {value:.5f}")
        print(f"  Mean = {mean:.5f}   Mode (2 d.p.) = {mode_text}   Exact pi = {math.pi:.5f}")
        csv_rows.append([n] + [round(v, 5) for v in estimates] + [round(mean, 5), mode_text])

    header = ["N"] + [f"Run{i}" for i in range(1, REPEATS + 1)] + ["Mean", "Mode_2dp"]
    save_csv("repeats_radius1.csv", header, csv_rows)
    print("\nSaved results/repeats_radius1.csv")


if __name__ == "__main__":
    main()