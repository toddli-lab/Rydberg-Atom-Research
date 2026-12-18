"""Weak-probe three-level ladder EIT response and Doppler averaging.

All detunings, Rabi frequencies and coherence decay rates are angular
frequencies (rad/s). Positive velocity is along the probe wavevector.
The returned response is normalized coherence, not absolute susceptibility.
"""
from __future__ import annotations
import numpy as np
from scipy.constants import k as BOLTZMANN, pi


def ladder_coherence_response(
    probe_detuning_rad_s: float | np.ndarray,
    coupling_detuning_rad_s: float | np.ndarray,
    coupling_rabi_rad_s: float,
    gamma_21_rad_s: float,
    gamma_31_rad_s: float,
) -> np.ndarray:
    """Return weak-probe linear coherence for a stationary ladder atom.

    Convention: rho21/Omega_p = (i/2)*(gamma31+i*delta2) /
    ((gamma21+i*delta1)*(gamma31+i*delta2)+|Omega_c|^2/4).
    Gamma values are coherence decay rates, not population decay rates.
    """
    if coupling_rabi_rad_s < 0 or gamma_21_rad_s <= 0 or gamma_31_rad_s <= 0:
        raise ValueError("Rabi frequency must be >= 0 and decay rates > 0")
    d1 = np.asarray(probe_detuning_rad_s, dtype=float)
    d2 = d1 + np.asarray(coupling_detuning_rad_s, dtype=float)
    numerator = 0.5j * (gamma_31_rad_s + 1j * d2)
    denominator = (
        (gamma_21_rad_s + 1j * d1) * (gamma_31_rad_s + 1j * d2)
        + coupling_rabi_rad_s**2 / 4.0
    )
    return numerator / denominator


def maxwell_boltzmann_velocity_grid(
    temperature_k: float, mass_kg: float, points: int = 401, extent_sigma: float = 5.0
) -> tuple[np.ndarray, np.ndarray]:
    """Return 1-D thermal velocity grid and normalized probability density."""
    if temperature_k <= 0 or mass_kg <= 0 or points < 11 or extent_sigma <= 0:
        raise ValueError("Require positive temperature/mass/extent and points >= 11")
    sigma_v = np.sqrt(BOLTZMANN * temperature_k / mass_kg)
    velocity = np.linspace(-extent_sigma * sigma_v, extent_sigma * sigma_v, points)
    weights = np.exp(-0.5 * (velocity / sigma_v) ** 2)
    weights /= np.trapz(weights, velocity)
    return velocity, weights


def doppler_averaged_ladder_response(
    probe_detuning_rad_s: float | np.ndarray,
    coupling_detuning_rad_s: float,
    coupling_rabi_rad_s: float,
    gamma_21_rad_s: float,
    gamma_31_rad_s: float,
    probe_wavelength_m: float,
    coupling_wavelength_m: float,
    temperature_k: float,
    mass_kg: float,
    velocity_points: int = 401,
) -> np.ndarray:
    """Average response over 1-D thermal velocities for counter-propagating beams."""
    if probe_wavelength_m <= 0 or coupling_wavelength_m <= 0:
        raise ValueError("Wavelengths must be positive")
    velocity, weights = maxwell_boltzmann_velocity_grid(
        temperature_k, mass_kg, velocity_points
    )
    probe = np.asarray(probe_detuning_rad_s, dtype=float)
    kp = 2 * pi / probe_wavelength_m
    kc_abs = 2 * pi / coupling_wavelength_m
    k_eff = kp - kc_abs
    d1 = probe[..., None] - kp * velocity
    d2 = probe[..., None] + coupling_detuning_rad_s - k_eff * velocity
    numerator = 0.5j * (gamma_31_rad_s + 1j * d2)
    denominator = (
        (gamma_21_rad_s + 1j * d1) * (gamma_31_rad_s + 1j * d2)
        + coupling_rabi_rad_s**2 / 4.0
    )
    return np.trapz((numerator / denominator) * weights, velocity, axis=-1)
