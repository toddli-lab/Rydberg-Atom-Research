# Three-level ladder EIT model

## System

The project reference ladder is Cs 6S1/2 -> 6P3/2 -> nD5/2, driven by 852 nm probe and 509 nm coupling light in counter-propagating geometry. Exact hyperfine and Zeeman sublevels must be stated before assigning transition strengths or Rabi frequencies.

## Current implementation

The functions in src/rydberg_research/eit.py evaluate a weak-probe, steady-state three-level ladder coherence. Detunings, Rabi frequencies and coherence decay rates are angular frequencies in rad/s. The output is normalized coherence, not absolute susceptibility or transmission.

The Doppler averaging function integrates a one-dimensional Maxwell-Boltzmann velocity distribution and applies counter-propagating Doppler shifts.

## Deliberate limitations

The current model omits hyperfine and Zeeman manifolds, polarization Clebsch-Gordan factors, laser linewidth and phase noise, transit-time and collisional broadening, atom-atom interactions, spatial beam profiles, optical depth, microwave coupling and full density-matrix dynamics.

The gamma parameters are coherence decay rates. Do not substitute population decay rates without deriving the relation for the chosen model.

## Validation steps

1. Verify sign convention against a known analytic three-level limit.
2. Compare Doppler-free and Doppler-averaged spectra.
3. Fit measured EIT traces and inspect residuals and parameter covariance.
4. Compare fitted linewidths and Rabi frequencies with independent power and beam-waist measurements.
5. Only then use the model to support quantitative claims.
