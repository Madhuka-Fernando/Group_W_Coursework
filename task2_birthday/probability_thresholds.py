"""Find and confirm group sizes needed for 50%, 90%, and 99% shared-birthday probability."""

import math
import random

DAYS = 365
TARGETS = [0.5, 0.9, 0.99]
TRIALS = 5000


def exact(n):
    """Exact probability that at least two of n people share a birthday."""
    return 1 - math.perm(DAYS, n) / DAYS ** n


def smallest_group(target):
    """Smallest group size whose exact probability exceeds target."""
    n = 2
    while exact(n) <= target:
        n += 1
    return n


def simulate(n, trials):
    """Estimate shared-birthday probability over the given number of trials."""
    matches = 0
    for _ in range(trials):
        birthdays = [random.randint(1, DAYS) for _ in range(n)]
        if len(set(birthdays)) < n:
            matches += 1
    return matches / trials


def main():
    print(
        f"{'Target':>7} {'n':>4} {'Exact P(n)':>11} {'Sim P(n)':>9} "
        f"{'Exact P(n-1)':>13} {'Sim P(n-1)':>11}"
    )
    for target in TARGETS:
        n = smallest_group(target)
        print(
            f"{target:>7.2f} {n:>4} {exact(n):>11.4f} {simulate(n, TRIALS):>9.4f} "
            f"{exact(n - 1):>13.4f} {simulate(n - 1, TRIALS):>11.4f}"
        )

    print(
        f"\nSimulation uses {TRIALS} groups per row, so values can differ from exact "
        f"by about +/- 0.01."
    )


if __name__ == "__main__":
    main()
