# AI assistance (A7/A8) declared — see Generative AI Declaration.
"""Task 2: Exact birthday probability and smallest group size with P > 0.5."""

import math

DAYS = 365


def ways_all_different(n):
    return math.perm(DAYS, n)


def p_shared(n):
    p_all_different = ways_all_different(n) / DAYS ** n
    return 1 - p_all_different


def smallest_group_over_half():
    n = 2
    while p_shared(n) <= 0.5:
        n += 1
    return n


def main():
    n = 23

    print(f"Group of {n} people")
    print(f"Ways all birthdays differ = {ways_all_different(n):.4e}")
    print(f"Total possible outcomes = 365^{n} = {DAYS ** n:.4e}")
    print(f"P(all different) = {1 - p_shared(n):.6f}")
    print(f"P(at least one shared) = {p_shared(n):.6f}")

    smallest = smallest_group_over_half()

    print(f"\nSmallest group size with P > 0.5: {smallest}")
    print(f"P({smallest - 1}) = {p_shared(smallest - 1):.4f} (below 0.5)")
    print(f"P({smallest}) = {p_shared(smallest):.4f} (exceeds 0.5)")

    print("\nn  P(shared)")
    for k in range(1, 31):
        print(f"{k:>2}  {p_shared(k):.4f}")


if __name__ == "__main__":
    main()