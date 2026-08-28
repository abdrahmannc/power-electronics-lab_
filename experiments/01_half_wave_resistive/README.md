# Experiment 01 — Half-Wave Rectifier with Resistive Load

## Objective

Study the operation of a single-diode half-wave rectifier with a purely resistive load.

The experiment aims to understand the relationship between the AC input waveform, diode conduction, and the resulting DC output.

The theoretical behavior will be analyzed mathematically and later compared with circuit simulation and, where possible, hardware measurements.

---

## Circuit

### Circuit Configuration

The circuit consists of:

- AC sinusoidal voltage source
- Single diode
- Resistive load \(R_L\)

### Schematic

The circuit schematic will be added here.

---

## Given Parameters

| Parameter | Value |
|---|---:|
| Input voltage | TBD |
| Frequency | TBD |
| Diode | TBD |
| Load resistance \(R_L\) | TBD |

---

## Theoretical Analysis

### 1. Input Voltage

The input voltage is represented as:

$$
v_s(t) = V_m \sin(\omega t)
$$

where:

- \(V_m\) is the peak input voltage
- \(\omega\) is the angular frequency

---

### 2. Diode Conduction

Determine the intervals during which the diode is:

- Forward biased
- Reverse biased

From this, derive the expected output waveform.

---

### 3. Output Voltage

Determine the mathematical expression for:

$$
v_o(t)
$$

during the conduction and non-conduction intervals.

---

### 4. DC Average Value

Calculate the average output voltage over one complete period:

$$
V_{DC} = \frac{1}{T}\int_0^T v_o(t)\,dt
$$

---

### 5. RMS Value

Calculate:

$$
V_{RMS}
$$

from the output waveform.

---

### 6. Load Current

Determine the load current:

$$
i_L(t) = \frac{v_o(t)}{R_L}
$$

and calculate the relevant average and RMS quantities.

---

### 7. Power

Determine the power delivered to the resistive load.

---

## Expected Results

Before running the simulation, predict:

- Input waveform
- Output waveform
- Diode conduction interval
- DC output
- RMS output
- Load current
- Load power

The predictions will be compared with the simulation results.

---

## Simulation

### LTspice

The circuit will be recreated in LTspice.

The simulation will be used to observe:

- Input voltage
- Output voltage
- Diode voltage
- Diode current
- Load current

Simulation files will be stored in:

```text
simulation/


Simulation and experimental results will be documented here.

Relevant plots and measurements will be stored in:

results/
Theory vs Simulation
Quantity	Theory	Simulation	Difference
V
DC
	​

	TBD	TBD	TBD
V
RMS
	​

	TBD	TBD	TBD
I
DC
	​

	TBD	TBD	TBD
I
RMS
	​

	TBD	TBD	TBD
Load Power	TBD	TBD	TBD
Experimental Validation

If the circuit is implemented physically, measurements will be compared with the theoretical and simulation results.

Measurements will include, where applicable:

Input voltage
Output voltage
Load current
Diode behavior
DC component
RMS value
Error Analysis

Any significant difference between theoretical, simulated, and measured results will be investigated.

Possible sources include:

Diode forward voltage
Source resistance
Component tolerances
Measurement uncertainty
Oscilloscope limitations
Non-ideal diode behavior
Engineering Conclusions

To be completed after the analysis, simulation, and measurements.

The conclusion should answer:

What did we expect?
What actually happened?
Why?
How well did theory predict the circuit?
What changed when non-ideal effects were considered?
What was learned from the experiment?
Files
01_half_wave_resistive_load/
│
├── README.md
├── schematic/
├── simulation/
├── calculations/
└── results/
Status

In Progress