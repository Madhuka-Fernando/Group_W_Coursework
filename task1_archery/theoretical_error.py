"""Extension A1: theoretical standard error of the Monte Carlo pi estimate.

Each arrow is a hit with probability p = pi * r^2 / 4, so hits ~ Binomial(N, p).
The estimator is pi_hat = (4 / r^2) * hits / N, so

    Var(pi_hat) = (4 / r^2)^2 * p * (1 - p) / N
    SD(pi_hat)  = C / sqrt(N)

    r = 1.0 : C = sqrt(pi * (4 - pi))  = 1.6422
    r = 0.5 : C = sqrt(pi * (16 - pi)) = 6.3558   (about 3.87 times noisier)
"""

import math

SAMPLE_SIZES = [1_000, 10_000, 100_000, 1_000_000]


def theory_sd(n, radius):
    """Theoretical standard deviation of the pi estimate for n arrows."""
    p = math.pi * radius ** 2 / 4
    return (4 / radius ** 2) * math.sqrt(p * (1 - p) / n)


def main():
    print(f"{'N':>10} {'SD (r=1)':>10} {'SD (r=0.5)':>11} {'Ratio':>7}")
    for n in SAMPLE_SIZES:
        sd_full = theory_sd(n, 1.0)
        sd_bull = theory_sd(n, 0.5)
        print(f"{n:>10} {sd_full:>10.5f} {sd_bull:>11.5f} {sd_bull / sd_full:>7.2f}")

    # with N = 1 the standard deviation equals the constant C
    c_full = theory_sd(1, 1.0)
    c_bull = theory_sd(1, 0.5)
    print(f"\nSD = C / sqrt(N) with C = {c_full:.4f} (r=1) and C = {c_bull:.4f} (r=0.5)")
    print("Each 100-fold increase in N reduces the SD by a factor of 10.")


if __name__ == "__main__":
    main()
