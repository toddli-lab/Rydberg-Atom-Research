# Development roadmap

## Phase 1 — Reproducible foundation
- [x] Repository structure and scientific conventions
- [x] Ideal resonant AT field conversion with peak/RMS distinction
- [x] Plane-wave power density and effective-aperture utilities
- [x] Hann-window FFT amplitude spectrum
- [x] Unit tests and runnable examples

## Phase 2 — Atomic data and EIT
- [ ] Traceable Cs-133 quantum-defect and dipole-matrix-element dataset
- [ ] State labels including n, l, j, m_j and hyperfine/Zeeman specification
- [ ] ARC comparison workflow with pinned dependency/version
- [ ] EIT three-level susceptibility model with Doppler averaging
- [ ] Parameter fitting with confidence intervals and residual diagnostics

## Phase 3 — Microwave measurement and receiver
- [ ] Multi-level AT model with polarization and Zeeman channels
- [ ] Field calibration and uncertainty propagation
- [ ] Receiver noise model and sensitivity in V/m/sqrt(Hz)
- [ ] Effective-aperture/coupling model justified for actual sensor geometry
- [ ] Superheterodyne chain budget: conversion loss, noise figure, gain and compression
- [ ] QPSK/IF demodulation and EVM/SNR analysis

## Phase 4 — Experimental automation and publication
- [ ] Standardized raw-data metadata and immutable data workflow
- [ ] Automated figure/table generation
- [ ] Reproducibility manifests and environment lock
- [ ] Publication-quality notebooks and technical reports
- [ ] Release tagging and archival citation

A feature is research-ready only when equations and conventions are documented, input parameters have provenance, tests pass and an example reproduces the result from a clean environment.
