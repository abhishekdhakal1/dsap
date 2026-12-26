# DSAP Lab

Digital Signal Analysis and Processing (DSAP) lab exercises. Each lab lives in its own folder containing the Python script(s) for that lab and a `plots/` subfolder with the generated figures.

## Repository structure

```
dsap-lab/
└── Lab1 energy_power_signals/
    ├── energy_and_power_signal.py
    └── plots/
        ├── Amplitude_Power.png
        ├── Finite_Sequence.png
        ├── Nonperiodic_Complex_Energy_and_Power.png
        ├── Nonperiodic_Complex_Exponential.png
        ├── Nonperiodic_Cosine.png
        ├── Periodic_Complex_Energy_and_Power.png
        ├── Periodic_Complex_Exponential.png
        ├── Periodic_Cosine.png
        ├── Periodic_Finite_Sequence.png
        ├── Unit_Impulse.png
        └── Unit_Step.png
```

## Lab 1: Energy and Power Signals

**Folder:** [Lab1 energy_power_signals/](<./Lab1 energy_power_signals>)
**Script:** [energy_and_power_signal.py](<./Lab1 energy_power_signals/energy_and_power_signal.py>)

This lab analyzes discrete-time signals using finite symmetric windows `n = -N, ..., N`. For a signal `x[n]`, it computes the windowed energy `E_N = sum(|x[n]|^2)` and power `P_N = E_N / (2N + 1)`, and plots how these quantities evolve as the window size `N` grows. Every assignment signal is plotted alongside its energy/power trend curves, and the resulting figures are saved to `plots/`.

### Requirements

- Python 3
- `numpy`
- `matplotlib`

Install with:

```bash
pip install numpy matplotlib
```

### Running

From inside the `Lab1 energy_power_signals/` folder:

```bash
python energy_and_power_signal.py
```

Running the script creates the `plots/` folder (if it doesn't already exist), saves one PNG per assignment/study, and also displays each figure interactively.

### Assignments covered

1. **Finite sequence** — a one-shot pulse `x[n] = 1` for `n in {0, 1}` (else 0), and its periodic version repeated every 4 samples. Compares energy/power for a finite (energy) signal vs. a periodic (power) signal.
   - `Finite_Sequence.png`, `Periodic_Finite_Sequence.png`
2. **Unit step** `u[n]` — an energy-infinite, power-finite signal.
   - `Unit_Step.png`
3. **Unit impulse** `δ[n]` — a finite-energy signal.
   - `Unit_Impulse.png`
4. **Periodic complex exponential** `x[n] = exp(j(nπ/4 + 7π/4))` — real part, imaginary part, and magnitude are plotted, along with the energy/power trend.
   - `Periodic_Complex_Exponential.png`, `Periodic_Complex_Energy_and_Power.png`
5. **Non-periodic complex exponential** `x[n] = exp(jn)` — same breakdown as above, for a non-periodic signal.
   - `Nonperiodic_Complex_Exponential.png`, `Nonperiodic_Complex_Energy_and_Power.png`
6. **Cosine parameter studies** — compares a periodic cosine `cos(nπ/4)` against a non-periodic cosine `cos(n)`.
   - `Periodic_Cosine.png`, `Nonperiodic_Cosine.png`
7. **Amplitude, frequency, and phase studies** — verifies the theoretical power `A²/2` of `A·cos(nπ/4)` for several amplitudes `A`, checks power convergence at different frequencies `ω` and window sizes, and studies the effect of phase `φ` on power at `ω = π`.
   - `Amplitude_Power.png`
8. **Exponential parameter study** — computes `E_N`/`P_N` for the causal exponential `a^n·u[n]` over a range of decay/growth factors `a` (0.5 to 1.2), illustrating energy vs. power behavior as `a` crosses 1.
9. **Doubling-window test** — for `cos(nπ/4)`, `cos(n)`, `(0.5)^n·u[n]`, and `(1.2)^n·u[n]`, prints `E_N`/`P_N` at `N = 100, 200, 400, 800` to observe how energy/power scale as the window doubles.

### Generated plots

| File | Description |
| --- | --- |
| `Finite_Sequence.png` | Pulse signal `x[n]=1` for `n∈{0,1}` with energy/power vs. `N` |
| `Periodic_Finite_Sequence.png` | Periodic repetition of the pulse above, period 4 |
| `Unit_Step.png` | Unit step `u[n]` with energy/power vs. `N` |
| `Unit_Impulse.png` | Unit impulse `δ[n]` with energy/power vs. `N` |
| `Periodic_Complex_Exponential.png` | Real/imaginary/magnitude of the periodic complex exponential |
| `Periodic_Complex_Energy_and_Power.png` | Energy/power trend of the periodic complex exponential |
| `Nonperiodic_Complex_Exponential.png` | Real/imaginary/magnitude of the non-periodic complex exponential |
| `Nonperiodic_Complex_Energy_and_Power.png` | Energy/power trend of the non-periodic complex exponential |
| `Periodic_Cosine.png` | `cos(nπ/4)` with energy/power vs. `N` |
| `Nonperiodic_Cosine.png` | `cos(n)` with energy/power vs. `N` |
| `Amplitude_Power.png` | Theoretical sinusoidal power (`A²/2`) vs. amplitude `A` |
