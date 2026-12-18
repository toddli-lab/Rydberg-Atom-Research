# Rydberg Atom Research

A reproducible research toolkit for Cs-133 Rydberg-atom microwave sensing and quantum reception.

## Research scope

This repository connects the main parts of the project:

- Cs-133 Rydberg-state and transition-parameter management
- EIT ladder bookkeeping for the 852 nm probe and 509 nm coupling scheme
- Autler–Townes (AT) splitting and microwave electric-field inference
- Field-to-power conversion with explicit effective-aperture assumptions
- Superheterodyne weak-signal acquisition and spectral analysis
- Experimental records, simulation notes, literature and research outputs

**Scientific integrity:** atomic quantum defects, dipole matrix elements, linewidths and apparatus calibration constants are not guessed or silently hard-coded. Supply traceable values and record their source and uncertainty.

## Experimental reference configuration

| Item | Project reference |
|---|---|
| Atom | Cs-133 |
| Probe | 852 nm, 6S1/2 → 6P3/2 |
| Coupling | 509 nm, 6P3/2 → nD5/2 |
| Beam geometry | Counter-propagating |
| Strong-field route | AT splitting |
| Weak-signal route | Optical readout and superheterodyne reception |
| Acquisition | TiePie HS6, 16-bit (document actual settings per run) |
| Frequency reference | BeiDou-disciplined rubidium clock (record lock state per run) |

These are project notes, not a claim that every parameter is calibrated or unchanged.

## Quick start

Python 3.10 or newer is recommended.

~~~bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
~~~

Run examples:

~~~bash
python examples/at_field_inference.py
python examples/spectrum_analysis.py
~~~

## Repository structure

- src/rydberg_research/ — reusable scientific Python package
- examples/ — small runnable analysis examples
- tests/ — equation and numerical-convention tests
- docs/ — theory, experimental configuration and roadmap
- data/ — data policy and metadata templates; no private raw data
- notebooks/ — exploratory, reproducible notebooks
- references/ — literature records and reading notes
- results/ — derived results with provenance

## Calculation conventions

- SI units are used internally.
- Electric-field functions distinguish RMS from peak amplitude.
- Frequency is in Hz unless explicitly named otherwise.
- AT field inference requires a dipole matrix element in C·m and measured peak separation in Hz.
- Field-to-power conversion requires a justified effective aperture and propagation model. Field sensitivity alone is not received-power sensitivity.
- Experimental results should record calibration reference plane, bandwidth/RBW, averaging, window, sample rate and uncertainty.

## Scientific workflow

1. State the question, physical model, assumptions and expected observable.
2. Preserve raw data unchanged and record its origin and checksum where practical.
3. Process data with versioned scripts or notebooks.
4. Export figures and numerical results with units and metadata.
5. Add tests for reusable calculations and retain an interpretation note.
6. Cite the source of every atomic constant and fitted apparatus parameter.

Read the [theory notes](docs/theory.md), [ARC atomic-data workflow](docs/arc_and_atomic_data.md), [three-level EIT model](docs/eit_model.md), [experimental configuration](docs/experimental_configuration.md), [data policy](data/README.md) and [roadmap](docs/roadmap.md).

## Current maturity

This is an initial research-software foundation. It is not yet a validated atomic-structure solver, a full optical Bloch equation simulator or a calibrated receiver model. Such capabilities will be added only with explicit equations, traceable inputs and verification tests.

## Citation

Until a stable release and archival DOI exist, cite this repository URL and the exact commit hash used.
