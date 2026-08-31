# Experiment 01 — Half-Wave Rectifier with Resistive Load

## Objective

This experiment studies a single-phase half-wave rectifier feeding a purely resistive load.

The main goal is to connect the circuit behavior with its mathematical model:

* AC input waveform
* Diode conduction
* Conduction angle
* Rectified output waveform
* DC average value
* RMS value
* Load current
* Load power

The results are obtained through an independent analysis workflow:

```text
Hand / Analytical Theory
          ↓
     LTspice Simulation
          ↓
    Numerical Extraction
          ↓
      Python Analysis
          ↓
    Theory ↔ Simulation
```

The purpose is not only to obtain numerical values, but to understand **why the simulation produces the observed waveform and how closely the analytical model describes it.**

---

# 1. Circuit

## Circuit Configuration

The circuit consists of:

* sinusoidal AC voltage source
* single silicon diode
* purely resistive load $R_L$

## Schematic

![Half-Wave Rectifier Schematic](01_Schematic/Half_Wave_Rec.png)

The output node is labeled `out` in the LTspice schematic.

[Open schematic files →](01_Schematic/)

---

# 2. Design Inputs

The main design parameters are documented separately in:

[Open design inputs →](00_Requirements/design_inputs.md)

| Parameter               |               Value |
| ----------------------- | ------------------: |
| Input voltage           |        $16,V_{RMS}$ |
| Load resistance $R_L$   |         $1,k\Omega$ |
| Diode                   |             Silicon |
| Approx. forward voltage | $V_F \approx 0.7,V$ |

The source frequency and exact LTspice model parameters are defined in the requirements and simulation files.

---

# 3. Theoretical Analysis

## 3.1 Input Waveform

The sinusoidal input is described by:

$$
v_s(t)=V_m\sin(\omega t)
$$

where

$$
\omega=2\pi f
$$

and $V_m$ is the peak voltage.

For a sinusoidal source specified by RMS voltage:

$$
V_m=V_{RMS}\sqrt{2}
$$

For the $16,V_{RMS}$ input:

$$
V_m=16\sqrt{2}
$$

Therefore:

$$
\boxed{V_m\approx22.63\,V}
$$

---

## 3.2 Diode Conduction

For the practical silicon-diode model, the diode conducts when the instantaneous input voltage is greater than or equal to the forward voltage:

$$
V_m\sin\theta \geq V_F
$$

For this experiment:

$$
22.62\sin\theta \geq 0.7
$$

The conduction boundary is obtained from:

$$
22.62\sin\theta_{on}=0.7
$$

Therefore:

$$
\sin\theta_{on}=\frac{0.7}{22.62}
$$

and:

$$
\theta_{on}
=
\sin^{-1}\left(\frac{0.7}{22.62}\right)
\approx1.77^\circ
$$

Because the positive half-cycle is symmetric:

$$
\theta_{off}=180^\circ-\theta_{on}
$$

Therefore:

$$
\boxed{\theta_{off}\approx178.23^\circ}
$$

The total conduction angle is:

$$
\gamma=\theta_{off}-\theta_{on}
$$

Thus:

$$
\boxed{\gamma\approx176.46^\circ}
$$

The practical diode therefore conducts approximately over:

$$
1.77^\circ\leq\theta\leq178.23^\circ
$$

rather than over the complete ideal interval:

$$
0^\circ\leq\theta\leq180^\circ
$$

These conduction limits are used in the practical hand calculations for the DC average and RMS output values.

The detailed derivation is documented in:

[Open handwritten calculations →](02_Calculations/1_Handwritten/)

[Open final calculations →](02_Calculations/Final/)

---

## 3.3 Output Waveform

For the ideal diode model:

$$
v_o(\theta)=
\begin{cases}
V_m\sin\theta, & 0\leq\theta\leq\pi \\
0, & \pi<\theta<2\pi
\end{cases}
$$

where

$$
\theta=\omega t
$$

For the practical diode model, conduction occurs only when the input voltage is sufficiently positive to overcome the diode forward voltage.

Therefore, the practical waveform differs slightly from the ideal mathematical waveform.

The conduction interval calculated above is:

$$
1.77^\circ\leq\theta\leq178.23^\circ
$$

This practical conduction interval is important when calculating the actual DC and RMS values used for comparison with LTspice.

---

## 3.4 DC Average Value

The average output voltage over one complete period is:

$$
V_{DC}
=
\frac{1}{T}
\int_0^T v_o(t)\,dt
$$

For the ideal half-wave rectifier, the diode conducts over the complete positive half-cycle:

$$
0\leq\theta\leq\pi
$$

which gives the well-known result:

$$
V_{DC,\mathrm{ideal}}
=
\frac{V_m}{\pi}
$$

For the practical silicon-diode model, conduction begins only when:

$$
V_m\sin\theta\geq V_F
$$

Using the calculated conduction limits:

$$
\theta_{on}\approx1.77^\circ
$$

and:

$$
\theta_{off}\approx178.23^\circ
$$

the practical average value is evaluated over the actual conduction interval.

The hand calculation gives:

$$
\boxed{V_{DC,\mathrm{theory}}=6.85\,V}
$$

The detailed derivation is documented in:

[Open handwritten calculations →](02_Calculations/1_Handwritten/)

[Open final calculations →](02_Calculations/Final/)

---

## 3.5 RMS Value

The RMS output voltage is defined as:

$$
V_{RMS}
=
\sqrt{
\frac{1}{T}
\int_0^T v_o^2(t)\,dt
}
$$

For the practical diode model, the output is non-zero only during the calculated conduction interval.

Therefore, the RMS calculation uses the conduction limits obtained from the hand analysis rather than the ideal $0$ to $\pi$ interval.

The practical hand calculation gives:

$$
\boxed{V_{RMS,\mathrm{theory}}=10.569\,V}
$$

This value is particularly important because it determines the power dissipated by the resistive load.

---

## 3.6 Load Current

For a purely resistive load:

$$
i_L(t)=\frac{v_o(t)}{R_L}
$$

Therefore:

$$
I_{DC}=\frac{V_{DC}}{R_L}
$$

and:

$$
I_{RMS}=\frac{V_{RMS}}{R_L}
$$

With:

$$
R_L=1\,k\Omega
$$

the theoretical values are:

$$
\boxed{I_{DC,\mathrm{theory}}=6.85\,mA}
$$

$$
\boxed{I_{RMS,\mathrm{theory}}=10.569\,mA}
$$

---

## 3.7 Load Power

For a purely resistive load:

$$
P_{load}=\frac{V_{RMS}^2}{R_L}
$$

The hand calculation gives approximately:

$$
\boxed{P_{load,\mathrm{theory}}\approx112\,mW}
$$

---

# 4. Expected Behavior

Before running the simulation, the expected behavior is:

* sinusoidal AC input
* diode conduction during the positive portion of the cycle
* blocked current during the negative portion
* positive half-wave output voltage
* load current following the output voltage
* non-zero average output
* RMS output lower than the input RMS voltage
* resistive load power determined by the output RMS voltage
* practical diode conduction slightly shorter than the ideal $180^\circ$ interval

These expectations provide the reference against which the LTspice results are evaluated.

---

# 5. LTspice Simulation

The circuit was recreated in LTspice using the same electrical parameters as the theoretical model.

The simulation was used to inspect:

* input voltage
* output voltage
* diode voltage
* diode current
* load current
* instantaneous load power

## Simulated Waveforms

![LTspice Waveforms](03_Simulation/Waveforms.png)

The waveform confirms the expected half-wave rectification behavior: the negative half-cycle is blocked while the positive portion produces the load voltage and current.

[Open LTspice simulation files →](03_Simulation/)

The simulation files are kept together:

```text
03_Simulation/
├── circuit.asc
├── circuit.raw
└── Waveforms.png
```

---

## 5.1 Automated LTspice Measurements

LTspice `.MEAS` directives were used to extract average, RMS, and load-power quantities from the transient simulation.

The reported measurements were obtained over:

$$
2\,ms\leq t\leq20\,ms
$$

This measurement window avoids including the initial startup interval in the reported values.

The measured quantities were:

* $V_{DC}$
* $V_{RMS}$
* $I_{DC}$
* $I_{RMS}$
* $P_{load}$

The measurements are available through the LTspice SPICE Error Log.

The resulting values were transferred into a CSV file for further analysis.

---

# 6. Frequency-Domain Analysis

As a supporting analysis, an FFT of the simulated output waveform was performed to inspect its frequency-domain content.

![Output FFT](05_Results/plots/fft_output.png)

The FFT provides a complementary view of the rectified waveform.

While the time-domain waveform shows how the signal changes with time, the frequency-domain representation shows the frequency components associated with the rectified signal.

The FFT is included as a supporting analysis only. A detailed harmonic or THD analysis is outside the scope of this experiment.

In LTspice, the FFT can be viewed through:

**View → FFT**

The generated FFT figure is stored in:

```text
05_Results/plots/fft_output.png
```

---

# 7. Theory vs LTspice

The numerical comparison is:

| Quantity   | Unit |  Theory |  LTspice | Difference |  Error |
| ---------- | ---: | ------: | -------: | ---------: | -----: |
| $V_{DC}$   |    V |   6.850 |   6.9269 |    +0.0769 |  1.12% |
| $V_{RMS}$  |    V |  10.569 |  11.1936 |    +0.6246 |  5.91% |
| $I_{DC}$   |   mA |   6.850 |   6.9269 |    +0.0769 |  1.12% |
| $I_{RMS}$  |   mA |  10.569 |  11.1936 |    +0.6246 |  5.91% |
| $P_{load}$ |   mW | 112.000 | 125.2970 |   +13.2970 | 11.87% |

The raw comparison data is stored in:

[Open `theory_vs_ltspice.csv` →](05_Results/data/theory_vs_ltspice.csv)

---

## 7.1 Visual Comparison

The numerical data was processed with Python to produce the comparison plots.

![Theory vs LTspice](05_Results/plots/theory_vs_ltspice.png)

### Error

![Theory vs LTspice Error](05_Results/plots/theory_vs_ltspice_error.png)

The Python analysis script is available here:

[Open Python analysis →](04_Analysis/compare_theory_simulation.py)

The generated figures are stored in:

```text
05_Results/plots/
├── theory_vs_ltspice.png
├── theory_vs_ltspice_error.png
└── fft_output.png
```

---

# 8. Consistency Checks

Because the load is purely resistive, voltage and current should satisfy Ohm's law in both average and RMS form.

For the simulated RMS values:

$$
I_{RMS}
=
\frac{11.1936\,V}{1\,k\Omega}
\approx11.1936\,mA
$$

which agrees with the LTspice result.

Similarly:

$$
I_{DC}
=
\frac{6.9269\,V}{1\,k\Omega}
\approx6.9269\,mA
$$

The simulated load power is also consistent with:

$$
P_{load}
=
\frac{V_{RMS}^2}{R_L}
$$

giving:

$$
P_{load}\approx125.3\,mW
$$

These checks confirm that the simulated voltage, current, and power values are internally consistent with the $1,k\Omega$ resistive load.

---

# 9. Error Analysis

The comparison shows good agreement in the average quantities:

$$
V_{DC}:\quad 1.12\%\ \mathrm{difference}
$$

while the RMS quantities show a larger difference:

$$
V_{RMS}:\quad 5.91\%
$$

and consequently the load-power difference is larger:

$$
P_{load}:\quad 11.87\%
$$

This has a stronger effect on power because:

$$
P_{load}\propto V_{RMS}^2
$$

Possible contributors to the difference include:

* the non-ideal silicon diode model
* the assumed $V_F\approx0.7,V$ approximation
* the actual diode I–V characteristic used by LTspice
* the resulting conduction interval
* differences between the analytical approximation and the simulated device model
* the selected measurement interval

The discrepancy is therefore treated as an engineering question to investigate rather than automatically being classified as a simulation error.

---

# 10. Engineering Interpretation

The important result of this experiment is not simply the final numerical values.

The simulation confirms the fundamental behavior predicted by the analytical model:

1. The diode conducts only during the forward-biased portion of the input cycle.

2. The negative half-cycle is blocked.

3. The resistive load follows the rectified voltage.

4. The load current is directly related to the load voltage.

5. RMS voltage determines the average power dissipated by the resistor.

6. The non-ideal diode introduces a measurable difference from the idealized mathematical waveform.

7. The calculated conduction angle provides a direct explanation for why the practical analytical result differs from the ideal half-wave equations.

The comparison demonstrates the complete engineering workflow:

```text
Circuit Model
     ↓
Hand Calculation
     ↓
Circuit Simulation
     ↓
Numerical Extraction
     ↓
Python Analysis
     ↓
FFT
     ↓
Comparison
     ↓
Error Analysis
     ↓
Engineering Interpretation
```

The purpose of the simulation is therefore not to replace the calculation, but to test it against a more detailed circuit model.

---

# 11. Conclusion

The half-wave rectifier demonstrates how a single diode converts a sinusoidal AC waveform into a unidirectional pulsating output.

The hand calculations correctly predicted the general behavior of the circuit, while the LTspice simulation confirmed the expected rectification process.

The calculated practical conduction interval was:

$$
1.77^\circ\leq\theta\leq178.23^\circ
$$

with a total conduction angle of:

$$
\boxed{\gamma\approx176.46^\circ}
$$

This conduction angle was used in the practical hand calculations for the DC and RMS output values.

The DC quantities show close agreement between theory and LTspice, while the RMS and load-power values exhibit a larger discrepancy. This difference provides a useful starting point for investigating the exact behavior of the practical diode model and its conduction interval.

The FFT adds a compact frequency-domain perspective to the experiment without expanding the scope into detailed harmonic or THD analysis.

More importantly, the experiment establishes a reusable engineering workflow:

```text
Theory
→ Hand Calculation
→ LTspice
→ CSV
→ Python
→ FFT
→ Comparison
→ Error Analysis
→ Conclusion
```

This workflow will be carried forward to the RC and RL load experiments before moving toward controlled rectification.

---

# Project Structure

```text
01_half_wave_resistive_load/

│
├── README.md
│
├── 00_Requirements/
│   └── design_inputs.md
│
├── 01_Schematic/
│   └── Half_Wave_Rec.png
│
├── 02_Calculations/
│   ├── 1_Handwritten/
│   └── Final/
│
├── 03_Simulation/
│   ├── circuit.asc
│   ├── circuit.raw
│   └── Waveforms.png
│
├── 04_Analysis/
│   └── compare_theory_simulation.py
│
└── 05_Results/
    ├── data/
    │   └── theory_vs_ltspice.csv
    │
    └── plots/
        ├── theory_vs_ltspice.png
        ├── theory_vs_ltspice_error.png
        └── fft_output.png
```

---

# Status

**Completed — Theory, hand calculation, conduction-angle analysis, LTspice simulation, numerical comparison, Python analysis, FFT, and documentation completed.**

The remaining RMS discrepancy is documented as an engineering analysis point rather than hidden or treated as an unexplained simulation error.
