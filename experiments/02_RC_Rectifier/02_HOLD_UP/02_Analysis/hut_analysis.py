
"""
RC Half-Wave Rectifier — Hold-Up Time Analysis

Purpose:
    Compare the ideal RC capacitor discharge model with
    LTspice output-voltage measurements.

Project structure:
    02_HOLD_UP/
    ├── 01_Simulation/
    ├── 02_Analysis/
    │   └── hut_analysis.py
    └── 03_Results/
        ├── data/
        │   └── hut_measurements.csv
        └── plots/
"""

from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# ============================================================
# 1. PROJECT PATHS
# ============================================================

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent

DATA_DIR = PROJECT_DIR / "03_Results" / "data"
PLOTS_DIR = PROJECT_DIR / "03_Results" / "plots"

DATA_FILE = DATA_DIR / "hut_measurements.csv"
COMPARISON_FILE = DATA_DIR / "hut_theory_comparison.csv"

VOLTAGE_PLOT_FILE = PLOTS_DIR / "hut_discharge_comparison.png"
ERROR_PLOT_FILE = PLOTS_DIR / "hut_error.png"

# Create output directories automatically.
DATA_DIR.mkdir(parents=True, exist_ok=True)
PLOTS_DIR.mkdir(parents=True, exist_ok=True)


# ============================================================
# 2. CIRCUIT PARAMETERS
# ============================================================

R_LOAD = 100.0       # Load resistance [ohm]
CAPACITANCE = 2e-3   # Capacitance [F]
V_THRESHOLD = 18.0   # Minimum output voltage [V]

# Assumed AC failure time.
T_FAILURE = 85.2e-3  # [s]

# Available LTspice measurement at 85 ms.
V0 = 20.5053781687   # Initial voltage estimate [V]

# RC time constant.
TAU = R_LOAD * CAPACITANCE


# ============================================================
# 3. LOAD LTSPICE MEASUREMENTS
# ============================================================

if not DATA_FILE.exists():
    raise FileNotFoundError(
        f"\nMeasurement file not found:\n{DATA_FILE}\n\n"
        "Expected project structure:\n"
        "03_Results/data/hut_measurements.csv\n\n"
        "The CSV must contain these columns:\n"
        "time_ms,vout_ltspice_V"
    )

data = pd.read_csv(DATA_FILE)

required_columns = {"time_ms", "vout_ltspice_V"}

if not required_columns.issubset(data.columns):
    raise ValueError(
        "CSV must contain columns: "
        "'time_ms' and 'vout_ltspice_V'.\n"
        f"Found columns: {list(data.columns)}"
    )

data = data.copy()

# Convert time from milliseconds to seconds.
data["time_s"] = data["time_ms"] * 1e-3

# Reject invalid measurements.
if data.empty:
    raise ValueError("The measurement CSV contains no data.")

if data[["time_ms", "vout_ltspice_V"]].isna().any().any():
    raise ValueError("The CSV contains missing measurement values.")

data = data.sort_values("time_s").reset_index(drop=True)


# ============================================================
# 4. THEORETICAL RC DISCHARGE
# ============================================================

# Ideal capacitor discharge after source failure:
#
# Vc(t) = V0 * exp(-(t - T_FAILURE) / (R_LOAD * C))
#
# The model is valid only after the source has been disabled
# and the diode no longer supplies charging current.

data["vout_theory_V"] = np.nan

after_failure = data["time_s"] >= T_FAILURE

data.loc[after_failure, "vout_theory_V"] = (
    V0
    * np.exp(
        -(data.loc[after_failure, "time_s"] - T_FAILURE)
        / TAU
    )
)

# Signed and absolute differences.
data["error_V"] = (
    data["vout_ltspice_V"] - data["vout_theory_V"]
)

data["absolute_error_V"] = data["error_V"].abs()

# Percentage error relative to theoretical voltage.
data["error_percent"] = np.where(
    data["vout_theory_V"].notna()
    & (data["vout_theory_V"] != 0),
    100.0
    * data["error_V"]
    / data["vout_theory_V"],
    np.nan,
)


# ============================================================
# 5. THEORETICAL HOLD-UP TIME
# ============================================================

if V0 <= V_THRESHOLD:
    theoretical_hut = 0.0
else:
    theoretical_hut = (
        TAU * np.log(V0 / V_THRESHOLD)
    )

theoretical_crossing_time = (
    T_FAILURE + theoretical_hut
)

print("\n" + "=" * 60)
print("RC HALF-WAVE RECTIFIER — HUT ANALYSIS")
print("=" * 60)

print(f"Load resistance       : {R_LOAD:.2f} ohm")
print(f"Capacitance           : {CAPACITANCE * 1e3:.3f} mF")
print(f"RC time constant      : {TAU * 1e3:.3f} ms")
print(f"Assumed failure time  : {T_FAILURE * 1e3:.3f} ms")
print(f"Initial voltage V0    : {V0:.6f} V")
print(f"Voltage threshold     : {V_THRESHOLD:.3f} V")

print(
    f"Theoretical HUT       : "
    f"{theoretical_hut * 1e3:.3f} ms"
)

print(
    f"Theoretical crossing  : "
    f"{theoretical_crossing_time * 1e3:.3f} ms"
)


# ============================================================
# 6. ESTIMATE SIMULATED THRESHOLD CROSSING
# ============================================================

# Find the first pair of consecutive measurements that
# brackets a downward crossing of V_THRESHOLD.
#
# Linear interpolation estimates the crossing between samples.
# It is not a substitute for a direct LTspice measurement.

simulated_crossing_time = None

simulation_data = data[
    data["time_s"] >= T_FAILURE
].reset_index(drop=True)

for index in range(len(simulation_data) - 1):
    t1 = simulation_data.loc[index, "time_s"]
    t2 = simulation_data.loc[index + 1, "time_s"]

    v1 = simulation_data.loc[index, "vout_ltspice_V"]
    v2 = simulation_data.loc[index + 1, "vout_ltspice_V"]

    if v1 >= V_THRESHOLD and v2 < V_THRESHOLD:
        if v1 != v2:
            fraction = (
                (v1 - V_THRESHOLD) / (v1 - v2)
            )

            simulated_crossing_time = (
                t1 + fraction * (t2 - t1)
            )

        else:
            simulated_crossing_time = t2

        break

if simulated_crossing_time is not None:
    simulated_hut = (
        simulated_crossing_time - T_FAILURE
    )

    print(
        f"Estimated simulated crossing: "
        f"{simulated_crossing_time * 1e3:.3f} ms"
    )

    print(
        f"Estimated simulated HUT     : "
        f"{simulated_hut * 1e3:.3f} ms"
    )

    print(
        "Note: crossing time is interpolated "
        "from the supplied measurements."
    )
else:
    print(
        "Simulated crossing: not found in the "
        "available samples after the assumed failure time."
    )

    print(
        "Add measurements that bracket the downward "
        "crossing of 18 V."
    )


# ============================================================
# 7. THEORY VS LTSPICE COMPARISON
# ============================================================

comparison = data[
    data["vout_theory_V"].notna()
].copy()

comparison.to_csv(
    COMPARISON_FILE,
    index=False,
    float_format="%.9f",
)

print(f"\nComparison CSV saved:\n{COMPARISON_FILE}")

if not comparison.empty:
    mae = comparison["absolute_error_V"].mean()
    rmse = np.sqrt(
        np.mean(comparison["error_V"] ** 2)
    )

    print(f"Mean absolute error    : {mae:.6f} V")
    print(f"Root mean square error : {rmse:.6f} V")


# ============================================================
# 8. OUTPUT VOLTAGE PLOT
# ============================================================

fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(
    data["time_ms"],
    data["vout_ltspice_V"],
    "o-",
    color="tab:blue",
    linewidth=1.8,
    markersize=5,
    label="LTspice measurements",
)

ax.plot(
    data["time_ms"],
    data["vout_theory_V"],
    "--",
    color="tab:orange",
    linewidth=2,
    label="Ideal RC discharge model",
)

ax.axhline(
    V_THRESHOLD,
    color="tab:red",
    linestyle=":",
    linewidth=1.8,
    label=f"Voltage threshold = {V_THRESHOLD:.1f} V",
)

ax.axvline(
    T_FAILURE * 1e3,
    color="black",
    linestyle="--",
    linewidth=1.2,
    label="Assumed AC failure time",
)

ax.set_title("Hold-Up Discharge: Theory vs LTspice")
ax.set_xlabel("Time [ms]")
ax.set_ylabel("Output voltage [V]")

ax.grid(True, alpha=0.3)
ax.legend()
fig.tight_layout()

fig.savefig(
    VOLTAGE_PLOT_FILE,
    dpi=300,
    bbox_inches="tight",
)

plt.close(fig)

print(f"Voltage plot saved:\n{VOLTAGE_PLOT_FILE}")


# ============================================================
# 9. VOLTAGE ERROR PLOT
# ============================================================

if not comparison.empty:
    fig_error, ax_error = plt.subplots(figsize=(10, 5))

    ax_error.plot(
        comparison["time_ms"],
        comparison["error_V"],
        "o-",
        color="tab:purple",
        linewidth=1.8,
        markersize=5,
    )

    ax_error.axhline(
        0,
        color="black",
        linestyle="--",
        linewidth=1,
    )

    ax_error.set_title(
        "Voltage Error: LTspice - Theoretical Model"
    )

    ax_error.set_xlabel("Time [ms]")
    ax_error.set_ylabel("Voltage error [V]")

    ax_error.grid(True, alpha=0.3)
    fig_error.tight_layout()

    fig_error.savefig(
        ERROR_PLOT_FILE,
        dpi=300,
        bbox_inches="tight",
    )

    plt.close(fig_error)

    print(f"Error plot saved:\n{ERROR_PLOT_FILE}")
else:
    print("Error plot skipped: no post-failure samples.")


# ============================================================
# 10. FINAL SUMMARY
# ============================================================

print("\nGenerated outputs:")
print(f"  Data      : {COMPARISON_FILE}")
print(f"  Voltage   : {VOLTAGE_PLOT_FILE}")
print(f"  Error     : {ERROR_PLOT_FILE}")

print("\nAnalysis completed.")
print("=" * 60)