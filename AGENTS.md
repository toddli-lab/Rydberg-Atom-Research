# Research Agent Operating Rules

This repository supports reproducible research on Cs-133 Rydberg-atom microwave sensing. Agents working here must follow these rules.

## Scientific integrity
- Never invent atomic constants, material properties, calibration factors, uncertainty values, simulation results, citations, or experimental observations.
- Every externally sourced numerical parameter must carry a source, version/date, units, and (when available) uncertainty.
- Separate measured data, literature values, model assumptions, and hypotheses.
- State the validity range and limitations of every physical model.
- Check dimensional consistency, coordinate conventions, phasor convention, boundary conditions, and normalization.
- Do not describe a simulation as experimentally validated.

## Engineering workflow
1. Inspect the existing repository and reuse its conventions before adding code.
2. Write a short plan and define measurable acceptance criteria.
3. Make changes on a feature branch; do not push directly to main.
4. Prefer small, reviewable commits and modular, documented code.
5. Add tests for numerical functions, edge cases, and unit conversions.
6. Run the relevant tests and linters; report commands and actual outcomes.
7. Preserve raw inputs. Store derived data separately with metadata and SHA-256 checksums.
8. Never overwrite experimental data or user-authored files without explicit approval.

## Simulation discipline
- Do not claim HFSS/CST execution unless the software was actually available and the solver completed successfully.
- Record software/version, geometry parameters, materials and provenance, frequency range, ports, boundaries, mesh settings, convergence criteria, and solver status.
- Include mesh-convergence and energy/power-balance checks where applicable.
- Export field data with coordinate system, units, phase reference, and sampling definition.
- Validate a simplified analytical case before trusting a complex model.
- Treat optimizer output as a candidate, not proof of a global optimum.

## Agent roles
- Research: literature and prior-art search; report traceable references.
- Theory: derive equations and identify assumptions.
- Simulation: create/execute models and report solver evidence.
- Review: independently challenge assumptions, units, numerical stability, and reproducibility.
- Orchestrator: coordinate tasks and produce a decision-ready synthesis.

## Deliverables
Every substantial task should leave behind:
- a concise problem statement and acceptance criteria;
- parameter/provenance records;
- reproducible scripts or model setup instructions;
- test/validation evidence;
- limitations and unresolved questions;
- a short result summary.
