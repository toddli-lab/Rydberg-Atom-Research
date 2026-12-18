# AI Research Agent Workflow

## Purpose

Use Codex as an engineering/research agent around the existing Rydberg Atom Research toolkit. The aim is not to create agents that merely discuss a topic, but to create a traceable workflow that can inspect sources, derive models, prepare simulation inputs, execute available tools, validate outputs, and produce reproducible research artifacts.

## Operating model

A single orchestrator decomposes a research question into bounded tasks. Specialist roles can be run as separate Codex tasks or review passes; they do not need to be separate hosted services.

| Role | Responsibility | Required output |
|---|---|---|
| Orchestrator | Scope, plan, acceptance criteria, integration | Task plan and final decision memo |
| Research | Papers, patents, material/device data | Annotated source register |
| Theory | Electromagnetic and atomic model | Derivation, assumptions, units |
| Simulation | Geometry, solver setup, sweeps | Model files, run manifest, exports |
| Reviewer | Independent verification | Findings, severity, reproducibility verdict |

## Standard loop

1. **Frame** — define the physical question, frequency band, geometry envelope, target metrics, and constraints.
2. **Research** — collect sources and distinguish documented facts from assumptions.
3. **Model** — derive a simple analytical/reference model and specify units/conventions.
4. **Build** — generate geometry or solver inputs through documented APIs/scripts.
5. **Run** — execute the solver only when licensed software and a supported interface are available.
6. **Inspect** — check convergence, mesh sensitivity, boundary/port behavior, field maps, and power balance.
7. **Optimize** — vary a controlled parameter set; preserve baseline and candidate runs.
8. **Review** — an independent pass challenges the model and checks reproducibility.
9. **Report** — summarize findings, evidence, uncertainty, limitations, and next experiment.

## First pilot: dielectric-waveguide coupling structure

The first pilot studies a dielectric-waveguide-fed microwave structure intended to create a useful and sufficiently uniform field region around a Rydberg vapor cell near the selected microwave band.

The pilot is initially a *design study*, not a claim that a particular geometry is already feasible or superior. Before committing to detailed 3-D simulation, compare candidate architectures and establish a measurable field-quality metric.

### Candidate architectures to compare

- Dielectric rod/waveguide adjacent to or passing through a microwave enclosure.
- Dielectric guide with a localized coupling section near the vapor cell.
- Hybrid metallic enclosure and dielectric guiding section.
- A conventional waveguide reference model for calibration and comparison.

### Metrics

- Volume-averaged electric-field magnitude in the defined active atomic volume.
- Field-magnitude coefficient of variation and peak-to-average ratio in that volume.
- Field polarization consistency, using a declared coordinate basis.
- Coupling efficiency or accepted-power-normalized field, with the normalization stated.
- Reflection coefficient / return loss and bandwidth.
- Sensitivity to cell position, dimensions, and assembly tolerances.
- Overall package dimensions and practical optical access.

Do not optimize only the maximum field at one point. The target is a useful field distribution over the actual active atomic volume.

### Required run manifest

Each simulation run must record:
- run ID and parent/baseline ID;
- CAD/geometry parameter values and units;
- cell dimensions and active-volume definition;
- dielectric/metal material values, frequency dependence, and source;
- solver and version;
- ports, excitation, boundaries, and reference impedance;
- mesh settings and convergence history;
- frequency sweep;
- field-export coordinate system, units, phase convention, and sampling;
- solver completion status and warnings;
- post-processing script version and output checksums.

### Validation gates

A result is not accepted until:
1. A simplified structure agrees with an analytical or independently computed reference case.
2. Mesh refinement does not materially change the reported metrics.
3. Port and boundary setup are physically justified.
4. Power balance and S-parameter behavior are plausible.
5. Field metrics are computed over the same active volume for every candidate.
6. An independent review records remaining uncertainties.

## Tool integration strategy

Start with portable Python parameter generation, post-processing, plotting, and optimization. Add a solver adapter only after confirming the user's installed solver, version, license, and available automation interface.

- HFSS: investigate PyAEDT / AEDT scripting support for the installed version.
- CST: use the installed release's supported Python/VBA automation interface.
- Keep solver-specific code behind adapters so that geometry definitions and metrics remain reusable.
- A local solver must be run on the user's machine or another authorized machine; a GitHub connector cannot be assumed to have access to local licenses or desktop software.

## Human approval boundaries

Ask before:
- purchasing software, hardware, datasets, or services;
- launching unusually long/high-resource solver jobs;
- overwriting or deleting project files or raw data;
- changing the scientific objective or interpreting an unvalidated result as a finding.

The human researcher remains responsible for scientific interpretation and publication claims.
