"""Measured standard deviation of 10 repeated pi estimates vs theory (r = 1 m)."""
import math
import random
import statistics

SAMPLE_SIZES = [1_000, 10_000, 100_000, 1_000_000]
REPEATS = 10


def estimate_pi(n_arrows):
    """Run one archery experiment and return 4 * hits / N."""
    hits = 0
    for _ in range(n_arrows):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        if x * x + y * y <= 1:
            hits += 1
    return 4 * hits / n_arrows


def main():
    c = math.sqrt(math.pi * (4 - math.pi))
    print(f"{'N':>10} {'Mean':>9} {'Measured SD':>12} {'Theory SD':>10} "
          f"{'Measured/Theory':>16}")
    for n in SAMPLE_SIZES:
        estimates = [estimate_pi(n) for _ in range(REPEATS)]
        measured = statistics.stdev(estimates)
        theory = c / math.sqrt(n)
        print(f"{n:>10} {statistics.mean(estimates):>9.5f} {measured:>12.5f} "
              f"{theory:>10.5f} {measured / theory:>16.2f}")
    print("\nA ratio near 1 means the measured spread matches the theory.")


if __name__ == "__main__":
    main()