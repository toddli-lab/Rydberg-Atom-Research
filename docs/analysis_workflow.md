# Analysis workflow and model boundaries

## EIT fitting
The stationary fitter estimates coupling Rabi frequency, detuning offset,
scale and baseline while holding the two coherence decay rates fixed. This
reduces degeneracy. Establish whether the measured optical signal follows the
real or imaginary part of the model coherence and determine detector sign
before interpreting the fitted scale. Doppler averaging, hyperfine structure,
Zeeman structure, laser noise and transit-time broadening are not included.
Run python examples/fit_eit_spectrum.py for a synthetic demonstration.

## Dressed-state calculation
The multilevel helper diagonalizes a user-defined rotating-frame Hamiltonian.
State detunings and Rabi couplings must be supplied explicitly in Hz. It does
not infer Cs hyperfine states, Clebsch-Gordan coefficients, polarization
selection rules or microwave matrix elements.

## Weak-signal receiver budget
Field ASD (V m^-1 Hz^-1/2) becomes equivalent available power ASD only after
an effective aperture is supplied. Integrated power depends on equivalent
noise bandwidth, not automatically FFT bin width or nominal RBW. Include
polarization mismatch and calibration reference plane.

## Data handling
The CSV adapter reads ordinary numeric text exports with named columns.
Preserve raw files, record SHA-256, sample rate, channel, units, acquisition
range, termination, time reference, instrument settings and processing
version. examples/analyze_scope_csv.py checks sample uniformity and exports
amplitude spectrum, PSD and a metadata sidecar. Proprietary TiePie project
or binary formats are not guessed here.

## Reproducibility checklist
- Record atom, transition, n, l, j, mj/F/mF, polarization and magnetic field.
- Record laser wavelengths, powers at the cell, beam diameters and directions.
- Record microwave frequency, polarization, field reference and geometry.
- Record sample rate, record length, channel range, termination, averaging,
  trigger settings and frequency-reference lock state.
- Preserve raw data and checksum; save fit parameters, units and residuals.
- Do not equate cell geometric area with atomic effective aperture.
