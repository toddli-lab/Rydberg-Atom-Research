"""Illustrative AT conversion. Replace the dipole with a verified Cs value."""

from rydberg_research.at_splitting import (
    peak_field_from_at_splitting,
    rms_field_from_at_splitting,
)

splitting_hz = 2.0e6
# Illustrative only: 1000 ea0. Not a Cs transition matrix element.
dipole_moment_c_m = 1000.0 * 1.602176634e-19 * 5.29177210903e-11

print(f"Peak field: {peak_field_from_at_splitting(splitting_hz, dipole_moment_c_m):.4g} V/m")
print(f"RMS field:  {rms_field_from_at_splitting(splitting_hz, dipole_moment_c_m):.4g} V/m")
print("Illustrative calculation only; do not use as a calibration.")
