"""Ideal resonant two-level Autler-Townes field inference."""

from scipy.constants import h


def peak_field_from_at_splitting(splitting_hz: float, dipole_moment_c_m: float) -> float:
    """Infer sinusoidal peak electric field in V/m.

    For an ideal resonantly driven two-level transition, the dressed-state
    peak separation is Delta_f = |d| E_peak / h. Real multilevel Cs spectra
    may require polarization, Zeeman, detuning and line-shape corrections.
    """
    if splitting_hz < 0:
        raise ValueError("splitting_hz must be non-negative")
    if dipole_moment_c_m <= 0:
        raise ValueError("dipole_moment_c_m must be positive")
    return h * splitting_hz / dipole_moment_c_m


def rms_field_from_at_splitting(splitting_hz: float, dipole_moment_c_m: float) -> float:
    """Infer sinusoidal RMS field in V/m under the same ideal relation."""
    return peak_field_from_at_splitting(splitting_hz, dipole_moment_c_m) / 2**0.5
