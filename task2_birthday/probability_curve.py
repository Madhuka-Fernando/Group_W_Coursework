# AI assistance (A7/A8) declared
"""Generate exact and simulated birthday probabilities for group sizes 1 to 60."""

import csv
import math
import os
import random

TOTAL_DAYS = 365
GROUP_LIMIT = 60
SAMPLES_PER_GROUP = 2000


def exact_coincidence_rate(n_people: int) -> float:
    """Exact probability of at least one shared birthday among `n_people`."""
    return 1.0 - (math.perm(TOTAL_DAYS, n_people) / (TOTAL_DAYS ** n_people))


def simulated_coincidence_rate(n_people: int, trials: int) -> float:
    """Simulated probability of a shared birthday over `trials` random groups."""
    matches = 0
    for _ in range(trials):
        birthdays = [random.randint(1, TOTAL_DAYS) for _ in range(n_people)]
        if len(set(birthdays)) < n_people:
            matches += 1
    return matches / trials


def get_results_path() -> str:
    """Ensure ../results directory exists and return its path."""
    folder_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results")
    os.makedirs(folder_path, exist_ok=True)
    return folder_path


def run_curve_simulation() -> None:
    group_range = list(range(1, GROUP_LIMIT + 1))
    exact_curve = [exact_coincidence_rate(size) for size in group_range]
    sim_curve = [simulated_coincidence_rate(size, SAMPLES_PER_GROUP) for size in group_range]

    out_folder = get_results_path()
    csv_output = os.path.join(out_folder, "birthday_curve.csv")

    with open(csv_output, "w", newline="") as out_file:
        csv_writer = csv.writer(out_file)
        csv_writer.writerow(["Group_size", "Exact_P", "Simulated_P"])
        for size, exact_p, sim_p in zip(group_range, exact_curve, sim_curve):
            csv_writer.writerow([size, round(exact_p, 5), round(sim_p, 5)])

    print(f"{'n':>3} {'Exact':>8} {'Simulated':>10}")
    for size in (10, 20, 23, 30, 40, 50, 60):
        print(f"{size:>3} {exact_curve[size - 1]:>8.4f} {sim_curve[size - 1]:>10.4f}")


if __name__ == "__main__":
    run_curve_simulation()