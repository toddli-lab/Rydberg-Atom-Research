# Rydberg Atom Research

A reproducible research toolkit for Cs-133 Rydberg-atom microwave sensing and quantum reception.

## Research scope
- Cs-133 fine-structure data through optional ARC adapter
- 852 nm probe / 509 nm coupling ladder-EIT response and spectrum fitting
- User-defined dressed-state Hamiltonians for small AT manifolds
- FFT amplitude spectra and power spectral density (PSD)
- Field sensitivity, effective-aperture and equivalent-power budgets
- CSV import, SHA-256 checksums and JSON analysis metadata
- RF cascade gain/noise-figure and complex-symbol EVM metrics

**Scientific integrity:** atomic quantum defects, dipole matrix elements,
hyperfine constants, linewidths and apparatus calibration constants are not
guessed or silently hard-coded. Supply traceable values and record sources.

## Quick start
~~~bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
~~~
For Cs atomic data, install pip install -e ".[arc]".

## Main modules
| Module | Purpose |
|---|---|
| atomic.py | Quantum-defect estimates with user-supplied defects |
| arc_adapter.py | Optional ARC Cs fine-structure data and dipole elements |
| eit.py / eit_fit.py | Ladder EIT, Doppler average and constrained stationary fit |
| multilevel.py | User-defined rotating-frame dressed-state Hamiltonian |
| at_splitting.py / uncertainty.py | Ideal AT field inference and first-order uncertainty |
| electromagnetics.py / receiver.py | Plane-wave and effective-aperture power budget |
| signal.py | Hann-window FFT amplitude and one-sided PSD |
| data_io.py | Named-column CSV import, SHA-256 and metadata sidecar |
| rf_chain.py | Cascaded gain, Friis noise figure and compression flags |
| modulation.py | Complex-symbol RMS EVM and EVM-derived SNR |

## Examples
~~~bash
python examples/at_field_inference.py
python examples/spectrum_analysis.py
python examples/fit_eit_spectrum.py
python examples/receiver_sensitivity_budget.py
python examples/analyze_scope_csv.py capture.csv --time-column time_s --signal-column voltage_v --output results/capture_fft.csv
~~~

## Model boundaries
- The EIT fitter assumes a stationary three-level atom and fixed coherence
  decay rates; it is not a full optical Bloch equation solver.
- The dressed-state utility uses a generic user-supplied Hamiltonian and does
  not automatically populate the Cs hyperfine/Zeeman basis.
- Field-to-power conversion requires justified effective aperture. Cell area
  is not automatically the atomic receiver effective aperture.
- CSV import supports ordinary numeric text exports only. Confirm TiePie
  export format before adding a vendor-specific parser.
- Ideal AT inference is not a replacement for multilevel spectral fitting.

## Documentation
- [Theory](docs/theory.md)
- [ARC atomic-data workflow](docs/arc_and_atomic_data.md)
- [Cs-133 atomic-data traceability](docs/cs133_atomic_data.md)
- [EIT model](docs/eit_model.md)
- [Analysis workflow](docs/analysis_workflow.md)
- [TiePie HS6 acquisition template](docs/tiepie_hs6_data_template.md)
- [Experimental configuration](docs/experimental_configuration.md)
- [Roadmap](docs/roadmap.md)

Cite this repository URL and exact commit hash until a stable release and DOI exist.
