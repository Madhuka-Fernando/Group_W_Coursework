# PUSL2018 – Computational Theory and Statistics for Computing

Group coursework repository for Monte Carlo simulation (Task 1) and Birthday Problem statistical analysis (Task 2).

## Repository Structure

- `task1_archery/` – Monte Carlo archery simulation and convergence analysis scripts
- `task2_birthday/` – Exact calculation, simulation, and threshold scripts for the Birthday Problem
- `excel/` – Shared Excel workbook (`PUSL2018_Simulation_Results.xlsx`)
- `results/` – Generated CSV outputs and plot figures

## How to Run

```bash
# Task 1: Monte Carlo Archery Simulation
python task1_archery/archery_simulation.py
python task1_archery/theoretical_error.py
python task1_archery/repeated_experiments.py
python task1_archery/measured_spread.py
python task1_archery/bullseye_simulation.py
python task1_archery/bullseye_variance.py

# Task 2: Birthday Problem
python task2_birthday/exact_probability.py
python task2_birthday/exponential_approx.py
python task2_birthday/birthday_simulation.py
python task2_birthday/probability_curve.py
python task2_birthday/threshold_confirmation.py
python task2_birthday/probability_thresholds.py
```
