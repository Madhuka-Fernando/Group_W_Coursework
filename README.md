# PUSL2018 – Computational Theory and Statistics for Computing

**Group W Coursework Repository** — Monte Carlo estimation of π (Task 1) and statistical analysis of the Birthday Problem (Task 2).

## How to Run

Requires **Python 3.8+** (`matplotlib` is only needed for `task2_birthday/probability_curve.py`: `pip install matplotlib`).

Run all scripts for each task from the repository root (`python` on Windows if needed):

```bash
python3 run_task1.py   # Runs all Task 1 (Archery Monte Carlo) scripts
python3 run_task2.py   # Runs all Task 2 (Birthday Problem) scripts
```

Individual scripts inside `task1_archery/` and `task2_birthday/` can also be executed directly.

> **Note:** Several scripts use random simulation, so re-running them generates slightly different values in `results/` compared to the committed outputs linked to `excel/Simulation_Results.xlsx` and the report.

---

## Task 1 – Archery Monte Carlo Simulation

### Core Deliverables

| File / Sheet                                                           | Description                                                              | Contributor |
| :--------------------------------------------------------------------- | :----------------------------------------------------------------------- | :---------: |
| `task1_archery/archery_simulation.py`                                  | Single-run estimation of π for r = 1.0 m (N = 1K to 1,000K)              |  Member 1   |
| `task1_archery/repeated_experiments.py`                                | 10 repeated runs per N with mean and 2 d.p. mode                         |  Member 2   |
| `task1_archery/bullseye_simulation.py`                                 | Single-run estimation for the smaller r = 0.5 m bullseye target          |  Member 3   |
| `excel/Simulation_Results.xlsx` (`Single_Runs`, `Repeats`, `Bullseye`) | Formula-driven data tables (`AVERAGE`, `STDEV.S`, `ROUND`, `MODE.SNGL`)  |  Member 4   |
| `excel/Simulation_Results.xlsx` (`Convergence_Plot`)                   | Semi-log (log₁₀ N) convergence chart comparing estimates against exact π |  Member 5   |

### Extended Analysis

| File / Sheet                                       | Description                                                           | Contributor |
| :------------------------------------------------- | :-------------------------------------------------------------------- | :---------: |
| `task1_archery/theoretical_error.py`               | Theoretical 1/√N standard deviation scaling (r = 1.0 m vs. r = 0.5 m) |  Member 1   |
| `task1_archery/measured_spread.py`                 | Measured vs. theoretical standard deviation ratio verification        |  Member 2   |
| `task1_archery/bullseye_variance.py`               | Repeated bullseye variance and ≈ 3.87× noise-ratio analysis           |  Member 3   |
| `excel/Simulation_Results.xlsx` (`Error_Analysis`) | Formula-linked theoretical vs. measured SD and noise-ratio comparison |  Member 4   |
| `excel/Simulation_Results.xlsx` (`Error_Plot`)     | Log-log standard deviation plot illustrating slope −1/2 decay         |  Member 5   |

---

## Task 2 – Birthday Problem

### Core Deliverables

| File / Output                              | Description                                                          | Contributor |
| :----------------------------------------- | :------------------------------------------------------------------- | :---------: |
| `task2_birthday/exact_probability.py`      | Exact shared-birthday probability (n = 1 to 30) and n = 23 threshold |  Member 6   |
| `task2_birthday/birthday_simulation.py`    | 500-trial Monte Carlo simulation at n = 23 with standard error       |  Member 7   |
| `task2_birthday/threshold_confirmation.py` | Threshold verification for n = 22 vs. n = 23 (500 & 10,000 trials)   |  Member 8   |

### Extended Analysis

| File / Output                              | Description                                                                             | Contributor |
| :----------------------------------------- | :-------------------------------------------------------------------------------------- | :---------: |
| `task2_birthday/exponential_approx.py`     | Exact probability vs. exponential approximation across n = 5 to 60                      |  Member 6   |
| `task2_birthday/probability_curve.py`      | Exact vs. simulated curve (n = 10 to 60) saved to `results/birthday_curve.csv` & `.png` |  Member 7   |
| `task2_birthday/probability_thresholds.py` | Exact and 5,000-trial simulated thresholds for 50% (n=23), 90% (n=41), and 99% (n=57)   |  Member 8   |

---

## Repository Integration & Outputs

- **`results/`** — Committed CSV outputs from Task 1 (`single_runs_radius1.csv`, `repeats_radius1.csv`, `single_runs_radius05.csv`, `bullseye_repeats.csv`) and Task 2 (`birthday_curve.csv`, `birthday_curve.png`).
- **`run_task1.py` & `run_task2.py`** — Unified task runners, PR reviews, branch integration (`main`), and final end-to-end verification handled by **Member 8**.
