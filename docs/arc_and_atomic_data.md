# ARC and Cs-133 atomic data workflow

## Why ARC

The Alkali Rydberg Calculator (ARC) provides a Caesium model and methods for level energies, quantum defects, radial dipole matrix elements and Zeeman-resolved dipole matrix elements. This project wraps a small subset; ARC remains optional.

Official documentation:
- https://arc-alkali-rydberg-calculator.readthedocs.io/en/latest/alkali_atom_data.html
- https://arc-alkali-rydberg-calculator.readthedocs.io/en/latest/generated/arc.alkali_atom_data.Caesium.html
- https://arc-alkali-rydberg-calculator.readthedocs.io/en/latest/generated/arc.alkali_atom_functions.AlkaliAtom.getQuantumDefect.html
- https://arc-alkali-rydberg-calculator.readthedocs.io/en/latest/generated/arc.alkali_atom_functions.AlkaliAtom.getDipoleMatrixElement.html

## Install and run

    pip install -e ".[arc,dev]"
    python examples/cs133_arc_lookup.py
    pytest

ARC conventions:
- getEnergy(n,l,j) returns energy relative to ionization in eV.
- getQuantumDefect(n,l,j) returns the state quantum defect.
- getDipoleMatrixElement(..., q) returns a Zeeman-resolved matrix element in units of a0*e; the adapter converts it to C m.
- q=-1,0,+1 labels spherical polarization components. Confirm the quantization axis and convention against the actual apparatus.

## Provenance requirements

For each published value, save ARC version, atom class, state quantum numbers, polarization component, model settings, retrieval date, units and any comparison with literature. Cite the underlying source used by ARC or independently validate it; citing ARC alone may be insufficient for a central physical claim.

## Scope and cautions

The adapter does not guarantee that a selected transition is populated or allowed for the apparatus polarization. Hyperfine-resolved calculations, magnetic-field mixing and field-dressed states require additional modeling.
