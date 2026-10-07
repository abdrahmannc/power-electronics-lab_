# Steady-State RC Half-Wave Rectifier — Requirements

## 1. Objective

Design and verify a low-voltage AC-to-DC converter based on a half-wave rectifier with a capacitor filter.

The circuit shall provide a sufficiently smooth DC voltage to a resistive load during normal steady-state operation.

---

## 2. Electrical Requirements

| Parameter              |      Requirement |
| ---------------------- | ---------------: |
| AC input voltage       |         15 V RMS |
| AC input frequency     |            50 Hz |
| Load resistance        |            100 Ω |
| Minimum output voltage |             18 V |
| Maximum output ripple  | 2 V peak-to-peak |

---

## 3. Operating Condition

The requirements above apply during **normal steady-state operation**.

The input source is assumed to be a low-voltage isolated AC source.

The load is represented by a fixed:

$$
R_L = 100\Omega
$$

---

## 4. Design Objective

The rectifier and capacitor filter shall be selected such that:

$$
V_{out,min}\ge18V
$$

and

$$
V_{ripple,pp}\le2V
$$

under the specified steady-state operating conditions.

---

## 5. Initial Design Assumption

For the first analytical design iteration, the diode forward voltage will be approximated as:

$$
V_D=0.7V
$$

This approximation will later be compared with a real diode model during component selection and simulation.

---

## 6. Verification Method

The design will be verified using:

1. Analytical calculations
2. Component selection
3. LTspice simulation
4. Comparison between calculated and simulated results

The steady-state phase will be considered complete only after the output-voltage and ripple requirements have been verified.
