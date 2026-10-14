# Half-Wave Rectifier — Hold-Up Analysis

## 1. Objective

Investigate the capacitor discharge behavior after AC supply failure and compare the theoretical RC model with LTspice simulation results.

This experiment focuses on **understanding and verifying hold-up behavior**, not designing for a specific hold-up duration.

## 2. Circuit Parameters

| Parameter                |        Symbol        |   Value |
| :----------------------- | :------------------: | ------: |
| AC source RMS voltage    | $V_{s,\mathrm{RMS}}$ |    15 V |
| Input frequency          |          $f$         |   50 Hz |
| Source peak voltage      |         $V_m$        | 21.21 V |
| Load resistance          |         $R_L$        |   100 Ω |
| Capacitance              |          $C$         |    2 mF |
| Diode forward voltage    |         $V_D$        | ≈ 0.7 V |
| Reference output voltage |      $V_{\min}$      |    18 V |

## 3. Theoretical Model

After AC interruption, assuming the diode is OFF and the capacitor discharges through the load:

$$
V_C(t)=V_{C0}e^{-t/(R_LC)}
$$

The RC time constant is:

$$
\tau=R_LC=100\times0.002=0.2\,\text{s}
$$

The theoretical time to reach the reference voltage is:

$$
t_{\mathrm{HUT}}=R_LC\ln\left(\frac{V_{C0}}{V_{\min}}\right)
$$

where \(V_{C0}\) is the capacitor voltage at the actual AC interruption instant.

## 4. LTspice Measurements

Selected simulation measurements:

|   Time | Output voltage |
| -----: | -------------: |
|  85 ms |      20.5054 V |
| 100 ms |      19.0412 V |
| 110 ms |      18.1125 V |
| 114 ms |      17.7538 V |
| 115 ms |      17.6653 V |

The output voltage decreases after the source interruption and crosses below the 18 V reference between 110 ms and 114 ms.

These readings describe the simulated waveform. A valid theory-versus-simulation comparison must use the same interruption instant and initial capacitor voltage.

## 5. Visualization

### Capacitor Discharge: Theory vs. LTspice

![Capacitor discharge comparison](03_Results/plots/hut_discharge_comparison.png)

### Voltage Error

![Voltage error plot](03_Results/plots/hut_error.png)

## 6. Conclusion

The simulation demonstrates the capacitor's ability to supply the load temporarily after AC failure. The measured waveform shows the expected voltage decay and eventual crossing below the 18 V reference.

This experiment establishes the basic hold-up concept. **It does not claim that a 50 ms hold-up requirement has been designed or verified.**

## 7. Project Files

| Path                                            | Description                       |
| ----------------------------------------------- | --------------------------------- |
| `01_Simulation/HOLD_UP.asc`                     | LTspice schematic                 |
| `02_Analysis/hut_analysis.py`                   | Python analysis and visualization |
| `03_Results/data/hut_measurements.csv`          | Simulation measurements           |
| `03_Results/data/hut_theory_comparison.csv`     | Theory-versus-simulation data     |
| `03_Results/plots/hut_discharge_comparison.png` | Discharge comparison plot         |
| `03_Results/plots/hut_error.png`                | Voltage error plot                |
