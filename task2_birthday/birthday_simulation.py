# AI assistance (A7/A8) declared
"""500-trial birthday coincidence simulation for a group of 23 people."""

import math
import random

PEOPLE_COUNT = 23
NUM_SIMULATIONS = 500
YEAR_DAYS = 365


def has_duplicate_birthday(size: int) -> bool:
    """Check whether a random group of `size` shares at least one birthday."""
    picked_days = [random.randint(1, YEAR_DAYS) for _ in range(size)]
    return len(set(picked_days)) < size


def theoretical_probability(n: int) -> float:
    """Compute exact probability of at least one shared birthday in n people."""
    return 1.0 - (math.perm(YEAR_DAYS, n) / (YEAR_DAYS ** n))


def run_simulation() -> None:
    shared_groups = 0
    for _ in range(NUM_SIMULATIONS):
        if has_duplicate_birthday(PEOPLE_COUNT):
            shared_groups += 1

    sim_prob = shared_groups / NUM_SIMULATIONS
    se = math.sqrt(sim_prob * (1.0 - sim_prob) / NUM_SIMULATIONS)
    exact_prob = theoretical_probability(PEOPLE_COUNT)

    print(f"Group size          : {PEOPLE_COUNT}")
    print(f"Trials              : {NUM_SIMULATIONS}")
    print(f"Groups with a match : {shared_groups}")
    print(f"Estimated probability: {shared_groups}/{NUM_SIMULATIONS} = {sim_prob:.4f}")
    print(f"Standard error      : about {se:.4f}")
    print(f"Exact probability   : {exact_prob:.4f}")


if __name__ == "__main__":
    run_simulation()
    