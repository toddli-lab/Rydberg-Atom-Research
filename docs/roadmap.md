# Development roadmap

## Implemented foundation
- [x] SI conventions, ideal resonant two-level AT field inference
- [x] Plane-wave power density and ideal antenna effective aperture
- [x] Hann-window FFT amplitude spectrum and one-sided PSD
- [x] ARC fine-structure adapter for Cs energies, quantum defects and DME queries
- [x] Three-level ladder EIT response and counter-propagating 1-D Doppler average
- [x] Stationary EIT least-squares fit with fixed coherence decay rates
- [x] Generic user-defined dressed-state Hamiltonian diagonalization
- [x] Field-ASD to equivalent power using explicit effective aperture and ENBW
- [x] First-order uncertainty propagation for ideal AT field inference
- [x] RF cascade gain/noise-figure/compression bookkeeping
- [x] Complex-symbol EVM and EVM-derived SNR metric
- [x] Generic numeric CSV import, SHA-256 and JSON metadata sidecar
- [x] Automated tests and runnable examples for implemented helpers

## Still requires verified project-specific inputs or dedicated development
- [ ] Curated Cs-133 hyperfine/Zeeman constants with source citations and uncertainty
- [ ] Full optical Bloch model with hyperfine, Zeeman, laser noise and transit effects
- [ ] Multilevel Cs AT Hamiltonian populated from verified basis and polarization matrix elements
- [ ] Experimental field calibration and complete uncertainty budget
- [ ] Effective-aperture/coupling model validated for the actual atomic sensor geometry
- [ ] TiePie HS6 native/project-file adapter after inspecting a real export sample
- [ ] Full IQ synchronization, carrier/timing recovery and QPSK demodulation chain
- [ ] Reproducibility environment lock, automated publication figures and release DOI

A feature is research-ready only after its equations and conventions are documented,
inputs have provenance, tests pass and a clean-environment example reproduces it.
