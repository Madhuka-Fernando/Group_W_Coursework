"""Task 2: Confirm by simulation the smallest group size with P(shared) > 0.5."""

import math
import random

DAYS = 365


def exact_probability(n):
    """Exact probability that at least two of n people share a birthday."""
    return 1 - math.perm(DAYS, n) / DAYS ** n


def smallest_group_over_half():
    """Smallest group size whose exact shared-birthday probability exceeds 0.5."""
    n = 2
    while exact_probability(n) <= 0.5:
        n += 1
    return n


def has_shared_birthday(group_size):
    """Return True if at least two people in a random group share a birthday."""
    birthdays = [random.randint(1, DAYS) for _ in range(group_size)]
    return len(set(birthdays)) < group_size


def simulate(group_size, trials):
    """Estimate shared-birthday probability over the given number of trials."""
    matches = sum(has_shared_birthday(group_size) for _ in range(trials))
    return matches / trials


def main():
    n = smallest_group_over_half()
    print(f"Smallest group size with exact P > 0.5: {n}")
    print(f"Exact P({n}) = {exact_probability(n):.4f}")
    print(f"Exact P({n - 1}) = {exact_probability(n - 1):.4f}\n")

    print(f"{'Group size':>10} {'Trials':>8} {'Simulated P':>12} {'Exact P':>9}")
    results = {}
    for size in (n - 1, n):
        for trials in (500, 10_000):
            est = simulate(size, trials)
            results[(size, trials)] = est
            print(f"{size:>10} {trials:>8} {est:>12.4f} {exact_probability(size):>9.4f}")

    big = results[(n, 10_000)]
    print(
        f"\nWith 10,000 trials, a group of {n} gives {big:.4f} "
        f"(exact {exact_probability(n):.4f}); a group of {n - 1} gives "
        f"{results[(n - 1, 10_000)]:.4f}."
    )
    print("The 500-trial runs are noisier (standard error about 0.022).")


if __name__ == "__main__":
    main()
