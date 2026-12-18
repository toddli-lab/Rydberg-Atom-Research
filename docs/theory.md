# Theory and calculation conventions

## Rydberg energy

A common first approximation for an alkali Rydberg state is

    E_nlj = E_ion - R_M / (n - delta_lj)^2

The quantum defect depends on atom and state. The package helper accepts a user-supplied defect and computes an approximate binding energy. It does not reproduce a complete Cs spectrum: fine structure, hyperfine structure, core-polarization terms, external-field mixing and state-dependent corrections may matter.

Record atom, n, l, j, m_j, quantum defect, source, uncertainty and model version.

## EIT transition bookkeeping

The project reference ladder is Cs 6S1/2 → 6P3/2 → nD5/2, driven by 852 nm probe and 509 nm coupling light in counter-propagating geometry. Exact detunings, Rabi frequencies and line strengths depend on hyperfine/Zeeman state, polarization, intensity and alignment.

A future EIT model should distinguish laser detunings and linewidths, one- and two-photon Doppler shifts, transit-time and collisional broadening, optical Rabi frequencies, microwave coupling, and density-matrix steady state versus transient response.

## Autler–Townes splitting

For an ideal resonantly driven two-level transition, the dressed-state separation in ordinary frequency is

    Delta_f = |d| E_peak / h

Thus E_peak = h Delta_f / |d|. For a sinusoidal field E_rms = E_peak / sqrt(2).

This is not a universal calibration. Real Cs manifolds may involve multiple Zeeman channels, polarization projection factors, detuning, line overlap, unequal strengths and fitting uncertainty. Use the matrix element for the actual states and polarization. State clearly whether the reported field is peak or RMS.

## Field strength is not received power

For a free-space plane wave, time-averaged power density is S = E_rms^2 / eta_0. A receiving model gives P_r = S A_e, where A_e is effective aperture. For an antenna, A_e = G lambda^2 / (4 pi).

An atomic sensor effective receiving area is not automatically the physical area of the vapor cell or optical beam. Any conversion from field sensitivity to power sensitivity must specify coupling geometry, polarization, bandwidth, impedance/power convention and effective aperture.

## Weak-signal spectral analysis

An FFT amplitude spectrum, power spectrum and power spectral density are different quantities. Window equivalent-noise bandwidth, coherent gain, sample rate, record duration, averaging and detector noise all affect comparison. The current helper returns a Hann-window-corrected one-sided peak-amplitude spectrum; it does not estimate dBm or RBW.

For receiver comparisons report input reference plane and calibrated losses; frequency and noise-equivalent bandwidth; sample rate, record length, window and averaging; noise floor and detection criterion; and whether values are peak, RMS, dBm, dBm/Hz or V/sqrt(Hz).
