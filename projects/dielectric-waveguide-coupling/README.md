# Dielectric-Waveguide Coupling Pilot

**Status:** problem framing / requirements capture  
**Research area:** Rydberg-atom microwave field and power measurement  
**Repository owner:** toddli-lab

## 1. Research question

Can a compact dielectric-waveguide or hybrid dielectric/metal coupling structure provide a well-characterized microwave electric field over the active volume of a Cs-133 Rydberg vapor cell, while retaining practical optical access and a useful operating bandwidth?

This is an open design question. No performance advantage is assumed before analysis and simulation.

## 2. Known project context

The broader research platform uses Cs-133 ladder-EIT with an 852 nm probe and 509 nm coupling laser. The microwave structure must accommodate the vapor cell and optical beams. Previous discussion considered higher-frequency operation where a conventional small rectangular waveguide may constrain cell integration.

The exact pilot frequency, cell dimensions, active atomic volume, dielectric material, and packaging envelope must be confirmed before a quantitative design is frozen.

## 3. Inputs required before full 3-D simulation

| Input | Current status | Notes |
|---|---|---|
| Center frequency / sweep band | To confirm | Do not assume a single frequency from prior exploratory discussion |
| Vapor-cell outer dimensions | To confirm | Include wall thickness and orientation |
| Active atomic volume | To define | Distinguish cell interior from full cell envelope |
| Optical beam paths | Preliminary context only | 852 nm and 509 nm counter-propagating geometry |
| Dielectric material | To select | Require frequency-dependent permittivity and loss tangent with source |
| Metal/enclosure material | To select | Include conductivity and surface treatment if relevant |
| Available package dimensions | To confirm | Include connectors, supports, and alignment access |
| Input power / port definition | To define | State accepted vs incident power normalization |
| Solver and version | To confirm | HFSS or CST, plus automation availability |

## 4. Candidate design families

1. Dielectric rod/guide coupled to a metallic enclosure.
2. Localized dielectric coupling section adjacent to the vapor cell.
3. Hybrid dielectric guide and resonant coupling feature.
4. Conventional rectangular-waveguide fixture as a reference baseline.

The reference baseline is important: it gives a comparison for field strength, uniformity, bandwidth, and practical integration.

## 5. Primary figures of merit

For the active atomic volume V, calculate:

- Mean field magnitude: mean(|E|) over V.
- Field uniformity: standard deviation(|E|) / mean(|E|).
- Peak-to-mean ratio: max(|E|) / mean(|E|).
- Polarization consistency in the chosen atomic quantization basis.
- Accepted-power-normalized field metric, explicitly defining the power reference.
- S11 / return loss and usable bandwidth.
- Sensitivity to cell displacement and manufacturing tolerances.

Report the field distribution, not just a single peak value. Keep the same active-volume mask and power normalization across all candidates.

## 6. Work packages

- [ ] WP0 — Confirm geometry, frequency, cell and packaging requirements.
- [ ] WP1 — Literature and prior-art survey; create a cited source register.
- [ ] WP2 — Analytical estimates and reference fixture definition.
- [ ] WP3 — Parametric CAD and solver adapter feasibility check.
- [ ] WP4 — Baseline full-wave model and mesh/convergence validation.
- [ ] WP5 — Candidate architecture comparison.
- [ ] WP6 — Parameter sweep / constrained optimization.
- [ ] WP7 — Independent review and reproducibility package.
- [ ] WP8 — Research decision: prototype, revise, or stop.

## 7. Data and evidence policy

Every parameter must be labeled as one of:
- measured;
- sourced from literature or a datasheet;
- assumed for exploratory modeling;
- derived.

Record source, access date, units, and uncertainty where available. Never replace missing values with fabricated precision.

## 8. Expected outputs

- Requirements and assumptions register.
- Annotated literature / patent matrix.
- Analytical reference calculations.
- Parametric CAD and solver project files (when solver access is available).
- Run manifests and exported field data.
- Comparison plots and optimization history.
- Independent review report.
- Final recommendation with limitations and next experimental validation.

## 9. Immediate next action

Confirm the seven critical inputs listed in section 3, then select the first baseline geometry. Until then, focus on literature review, analytical feasibility, and automation design rather than pretending to run a fully specified simulation.
