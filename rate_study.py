"""
Electrolyte limits in a Li-ion cell at higher C-rates.

Uses the DFN model in PyBaMM with Chen2020 parameters. The electrolyte
diffusivity and conductivity are scaled down together, and the discharge
is simulated at three C-rates to see how capacity and voltage change.
"""
import csv
import os

import matplotlib
matplotlib.use("Agg")   # save figures to file without opening a window
import matplotlib.pyplot as plt
import pybamm

# Settings
C_RATES = [0.5, 1, 2]
SCALES = [1.0, 0.5, 0.25, 0.1]   # fraction of the baseline value
KEYS = ["Electrolyte diffusivity [m2.s-1]", "Electrolyte conductivity [S.m-1]"]

os.makedirs("results", exist_ok=True)


def scaled(func, factor):
    """Return a new parameter function equal to factor * original function."""
    return lambda c_e, T: factor * func(c_e, T)


rows = []
fig, axes = plt.subplots(1, len(C_RATES), figsize=(13, 4), sharey=True)

for ax, rate in zip(axes, C_RATES):
    for scale in SCALES:
        # Start from the Chen2020 parameters and scale the electrolyte properties
        params = pybamm.ParameterValues("Chen2020")
        for key in KEYS:
            params[key] = scaled(params[key], scale)

        # DFN model, one full discharge from 100% charge down to 2.5 V
        sim = pybamm.Simulation(
            pybamm.lithium_ion.DFN(),
            parameter_values=params,
            experiment=pybamm.Experiment([f"Discharge at {rate}C until 2.5 V"]),
        )
        sol = sim.solve(initial_soc=1.0)

        capacity = sol["Discharge capacity [A.h]"].entries
        voltage = sol["Terminal voltage [V]"].entries
        ce_min = sol["Electrolyte concentration [mol.m-3]"].entries.min()

        rows.append([rate, scale, round(float(capacity[-1]), 3), round(float(ce_min), 1)])
        ax.plot(capacity, voltage, label=f"{scale:g} x baseline")

    ax.set_title(f"{rate}C")
    ax.set_xlabel("Discharge capacity [A h]")

axes[0].set_ylabel("Voltage [V]")
axes[-1].legend(title="Electrolyte D and conductivity")
fig.tight_layout()
fig.savefig("results/rate_study.png", dpi=200)

# Save the numbers
with open("results/results.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["C_rate", "scale", "capacity_Ah", "min_electrolyte_conc_mol_m3"])
    writer.writerows(rows)

for row in rows:
    print(row)