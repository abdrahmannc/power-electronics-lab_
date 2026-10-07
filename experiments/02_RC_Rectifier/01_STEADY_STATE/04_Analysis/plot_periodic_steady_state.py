import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# =========================================================
# PATHS
# =========================================================

BASE_DIR = Path(__file__).resolve().parents[1]

CSV_FILE = BASE_DIR / "05_Results" / "data" / \
    "Rectifier_Periodic_Steady_State_Analysis.csv"

PLOT_DIR = BASE_DIR / "05_Results" / "plots"
PLOT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = PLOT_DIR / "periodic_steady_state_convergence.png"


# =========================================================
# LOAD DATA
# =========================================================

df = pd.read_csv(CSV_FILE)

print("\nColumns found:")
print(df.columns.tolist())

print("\nData:")
print(df)


# =========================================================
# CLEAN COLUMN NAMES
# =========================================================

df.columns = (
    df.columns
    .str.strip()
    .str.replace("**", "", regex=False)
    .str.replace('"', '', regex=False)
)


# =========================================================
# FIND REQUIRED COLUMNS
# =========================================================

event_col = "Event"
vc_col = "VC_V"

if event_col not in df.columns:
    raise ValueError(
        f"Column '{event_col}' not found in CSV."
    )

if vc_col not in df.columns:
    raise ValueError(
        f"Column '{vc_col}' not found in CSV."
    )


# =========================================================
# SELECT BETA EVENTS
# =========================================================

beta_df = df[
    df[event_col]
    .astype(str)
    .str.strip()
    .str.lower()
    .str.startswith("beta")
].copy()


if beta_df.empty:
    raise ValueError(
        "No beta events were found in the CSV."
    )


# =========================================================
# NUMERIC VC
# =========================================================

beta_df[vc_col] = pd.to_numeric(
    beta_df[vc_col],
    errors="coerce"
)

beta_df = beta_df.dropna(subset=[vc_col])


# =========================================================
# EVENT LABELS
# =========================================================

beta_df["Event_Label"] = (
    beta_df[event_col]
    .astype(str)
    .str.strip()
)


# =========================================================
# STEADY-STATE DIFFERENCE
# =========================================================

if len(beta_df) >= 2:

    vc_last = beta_df.iloc[-1][vc_col]
    vc_previous = beta_df.iloc[-2][vc_col]

    delta_vc = vc_last - vc_previous

else:

    delta_vc = None


# =========================================================
# PLOT
# =========================================================

plt.figure(figsize=(10, 6))

plt.plot(
    beta_df["Event_Label"],
    beta_df[vc_col],
    marker="o",
    markersize=8,
    linewidth=2.2,
    color="royalblue",
    label=r"$V_C(\beta_n)$"
)


# =========================================================
# HIGHLIGHT LAST TWO EVENTS
# =========================================================

if len(beta_df) >= 2:

    plt.scatter(
        beta_df["Event_Label"].iloc[-2:],
        beta_df[vc_col].iloc[-2:],
        s=110,
        color="red",
        zorder=5,
        label="Final cycles"
    )


# =========================================================
# ANNOTATE VALUES
# =========================================================

for _, row in beta_df.iterrows():

    plt.annotate(
        f'{row[vc_col]:.6f} V',
        (
            row["Event_Label"],
            row[vc_col]
        ),
        xytext=(0, 10),
        textcoords="offset points",
        ha="center",
        fontsize=9
    )


# =========================================================
# STEADY-STATE ANNOTATION
# =========================================================

if delta_vc is not None:

    text = (
        "Periodic steady-state check\n"
        f"$V_C(\\beta_{{N-1}})$ = "
        f"{vc_previous:.6f} V\n"
        f"$V_C(\\beta_N)$ = "
        f"{vc_last:.6f} V\n"
        f"$\\Delta V_C$ = "
        f"{delta_vc:.6f} V"
    )

    plt.text(
        0.97,
        0.05,
        text,
        transform=plt.gca().transAxes,
        ha="right",
        va="bottom",
        fontsize=10,
        bbox=dict(
            boxstyle="round",
            facecolor="white",
            edgecolor="gray",
            alpha=0.9
        )
    )


# =========================================================
# FORMATTING
# =========================================================

plt.xlabel(
    r"Beta Event $\beta_n$",
    fontsize=12
)

plt.ylabel(
    r"Capacitor Voltage $V_C$ [V]",
    fontsize=12
)

plt.title(
    "Periodic Steady-State Convergence",
    fontsize=14,
    fontweight="bold"
)

plt.grid(
    True,
    which="both",
    linestyle="--",
    alpha=0.35
)

plt.legend()

plt.tight_layout()


# =========================================================
# SAVE
# =========================================================

plt.savefig(
    OUTPUT_FILE,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n============================================")
print("Periodic Steady-State Visualization")
print("============================================")
print(f"Input : {CSV_FILE}")
print(f"Output: {OUTPUT_FILE}")

if delta_vc is not None:
    print(f"\nDelta VC between final beta events = "
          f"{delta_vc:.9f} V")

print("\nDone.")