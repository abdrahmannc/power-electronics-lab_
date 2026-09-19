
"""
Experiment 01 — Half-Wave Rectifier with Resistive Load
=========================================================

Author:
    Mohamed

Purpose:
    Analyze and visualize the agreement between analytical theory
    and LTspice simulation results.

Input:
    05_Results/data/theory_vs_ltspice.csv

Expected CSV columns:
    Quantity, Unit, Theory, LTspice, Difference, ErrorPercent

Generated outputs:
    05_Results/plots/theory_vs_ltspice.png
    05_Results/plots/theory_vs_ltspice_error.png

Analysis workflow:
    CSV data
        ↓
    Pandas DataFrame
        ↓
    Theory vs LTspice comparison
        ↓
    Error analysis
        ↓
    Matplotlib plots

Notes:
    Voltage, current, and power quantities use different units.
    Therefore, they are visualized in separate plots rather than
    being combined on a single numerical axis.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


# ---------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------
from pathlib import Path
import pandas as pd

STEADY_STATE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    STEADY_STATE_DIR
    / "05_Results"
    / "data"
    / "theory_vs_ltspice.csv"
)

PLOT_DIR = (
    STEADY_STATE_DIR
    / "05_Results"
    / "plots"
)

results = pd.read_csv(DATA_FILE)

PLOT_DIR.mkdir(parents=True, exist_ok=True)

PLOT_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------
# Load results
# ---------------------------------------------------------------------

results = pd.read_csv(DATA_FILE)


# ---------------------------------------------------------------------
# Theory vs LTspice comparison
# ---------------------------------------------------------------------
#
# The quantities are separated according to their physical units.
# This prevents voltage, current, and power from being compared on
# the same numerical axis.
# ---------------------------------------------------------------------

groups = [
    (
        ["Vdc", "Vrms"],
        "Voltage (V)",
        "Voltage: Theory vs LTspice",
    ),
    (
        ["Idc", "Irms"],
        "Current (A)",
        "Current: Theory vs LTspice",
    ),
    (
        ["Pload"],
        "Power (W)",
        "Load Power: Theory vs LTspice",
    ),
]


fig, axes = plt.subplots(
    1,
    len(groups),
    figsize=(12, 4),
)


for ax, (quantities, ylabel, title) in zip(axes, groups):

    data = results[
        results["Quantity"].isin(quantities)
    ]

    data.plot(
        x="Quantity",
        y=["Theory", "LTspice"],
        kind="bar",
        ax=ax,
    )

    ax.set_xlabel("Quantity")
    ax.set_ylabel(ylabel)
    ax.set_title(title)

    ax.tick_params(
        axis="x",
        rotation=0,
    )

    ax.grid(
        axis="y",
        alpha=0.3,
    )


fig.suptitle(
    "RC Rectifer Steady State— Theory vs LTspice",
    fontsize=14,
)

fig.tight_layout()

comparison_file = PLOT_DIR / "theory_vs_ltspice.png"

fig.savefig(
    comparison_file,
    dpi=300,
    bbox_inches="tight",
)

plt.show()

plt.close(fig)


# ---------------------------------------------------------------------
# Error analysis
# ---------------------------------------------------------------------
#
# ErrorPercent is already calculated in the CSV:
#
#     Error (%) = |LTspice - Theory| / |Theory| × 100
#
# The plot highlights which quantities show the largest discrepancy.
# ---------------------------------------------------------------------

fig, ax = plt.subplots(
    figsize=(8, 4),
)

results.plot(
    x="Quantity",
    y="ErrorPercent",
    kind="bar",
    ax=ax,
    legend=False,
)

ax.set_xlabel("Quantity")
ax.set_ylabel("Absolute Error (%)")
ax.set_title("Experiment 02 — Theory vs LTspice Error")

ax.tick_params(
    axis="x",
    rotation=0,
)

ax.grid(
    axis="y",
    alpha=0.3,
)

fig.tight_layout()

error_file = PLOT_DIR / "theory_vs_ltspice_error.png"

fig.savefig(
    error_file,
    dpi=300,
    bbox_inches="tight",
)

plt.show()

plt.close(fig)


# ---------------------------------------------------------------------
# Console summary
# ---------------------------------------------------------------------

print("Analysis completed successfully.")
print()
print(f"Input data : {DATA_FILE}")
print(f"Comparison : {comparison_file}")
print(f"Error plot : {error_file}")
print()
print("Theory vs LTspice:")
print(results[[
    "Quantity",
    "Unit",
    "Theory",
    "LTspice",
    "Difference",
    "ErrorPercent",
]].to_string(index=False))