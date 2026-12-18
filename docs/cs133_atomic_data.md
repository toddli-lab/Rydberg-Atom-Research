# Cs-133 atomic data traceability

The optional ARC adapter provides fine-structure energies, quantum defects
and Zeeman-resolved dipole matrix elements. Install with pip install -e
".[arc]" and run the ARC lookup example.

For each result preserve ARC package version, state tuple (n,l,j,mj),
polarization component q, retrieval date and returned matrix element. Check
the installed ARC version's API and q convention before interpreting signs.

This repository intentionally does not hard-code unverified hyperfine
constants, Cs quantum-defect tables or laser linewidths. The current adapter
is not a hyperfine/Zeeman Hamiltonian solver. A complete Cs model still needs
verified hyperfine constants, magnetic-field terms, basis definitions,
polarization geometry and transition matrix elements with source citations.

Before experimental use, compare selected energies with an independent
authoritative source, confirm energy reference, verify selection rules and
polarization convention, and compare at least one dipole element with a
published value. Record package version and inputs with every result.
