"""Exponential approximation of the birthday problem compared with exact values."""

import math

DAYS = 365


def exact(n):
    """Exact probability that at least two of n people share a birthday."""
    return 1 - math.perm(DAYS, n) / DAYS ** n


def approx(n):
    """Exponential approximation: 1 - exp(-n(n-1) / 730)."""
    return 1 - math.exp(-n * (n - 1) / (2 * DAYS))


def main():
    print(f"{'n':>3} {'Exact':>8} {'Approx':>8} {'Difference':>11}")

    for n in (5, 10, 15, 20, 23, 30, 40, 50, 60):
        e, a = exact(n), approx(n)
        print(f"{n:>3} {e:>8.4f} {a:>8.4f} {a - e:>11.4f}")

    target = 2 * DAYS * math.log(2)
    n_real = (1 + math.sqrt(1 + 4 * target)) / 2

    print(f"\nn(n - 1) = 730 ln 2 = {target:.2f} -> n = {n_real:.2f}")
    print("So the approximation also gives a threshold of about 23 people.")


if __name__ == "__main__":
    main()