"""Weak-probe ladder EIT response and counter-propagating Doppler average."""
from __future__ import annotations
import numpy as np
from scipy.constants import k as BOLTZMANN, pi
from scipy.integrate import trapezoid


def _positive(name, value, allow_zero=False):
    if not np.isfinite(value) or (value < 0 if allow_zero else value <= 0):
        raise ValueError(f"{name} must be finite and {'non-negative' if allow_zero else 'positive'}")


def ladder_coherence_response(probe_detuning_rad_s, coupling_detuning_rad_s,
                              coupling_rabi_rad_s, gamma_21_rad_s, gamma_31_rad_s):
    """Return rho21/Omega_p; all frequencies are angular frequencies in rad/s.

    Convention: (i/2)*(gamma31+i*delta2) /
    ((gamma21+i*delta1)*(gamma31+i*delta2)+|Omega_c|^2/4).
    Gamma values are coherence decay rates, not population decay rates.
    """
    _positive("coupling_rabi_rad_s", coupling_rabi_rad_s, True)
    _positive("gamma_21_rad_s", gamma_21_rad_s)
    _positive("gamma_31_rad_s", gamma_31_rad_s)
    d1, dc = np.broadcast_arrays(np.asarray(probe_detuning_rad_s, float),
                                 np.asarray(coupling_detuning_rad_s, float))
    if not np.all(np.isfinite(d1)) or not np.all(np.isfinite(dc)):
        raise ValueError("detunings must be finite")
    d2 = d1 + dc
    numerator = 0.5j * (gamma_31_rad_s + 1j*d2)
    denominator = ((gamma_21_rad_s + 1j*d1)*(gamma_31_rad_s + 1j*d2)
                   + coupling_rabi_rad_s**2/4)
    return numerator / denominator


def maxwell_boltzmann_velocity_grid(temperature_k, mass_kg, points=401, extent_sigma=5.0):
    """Return a normalized one-dimensional thermal velocity distribution."""
    _positive("temperature_k", temperature_k)
    _positive("mass_kg", mass_kg)
    _positive("extent_sigma", extent_sigma)
    if points < 11:
        raise ValueError("points must be >= 11")
    sigma = np.sqrt(BOLTZMANN*temperature_k/mass_kg)
    velocity = np.linspace(-extent_sigma*sigma, extent_sigma*sigma, points)
    weights = np.exp(-0.5*(velocity/sigma)**2)
    weights /= trapezoid(weights, velocity)
    return velocity, weights


def doppler_averaged_ladder_response(probe_detuning_rad_s, coupling_detuning_rad_s,
        coupling_rabi_rad_s, gamma_21_rad_s, gamma_31_rad_s, probe_wavelength_m,
        coupling_wavelength_m, temperature_k, mass_kg, velocity_points=401):
    """Average response for counter-propagating probe and coupling beams."""
    for name, value in (("probe_wavelength_m", probe_wavelength_m),
                        ("coupling_wavelength_m", coupling_wavelength_m),
                        ("gamma_21_rad_s", gamma_21_rad_s),
                        ("gamma_31_rad_s", gamma_31_rad_s),
                        ("temperature_k", temperature_k), ("mass_kg", mass_kg)):
        _positive(name, value)
    _positive("coupling_rabi_rad_s", coupling_rabi_rad_s, True)
    velocity, weights = maxwell_boltzmann_velocity_grid(
        temperature_k, mass_kg, velocity_points)
    probe = np.asarray(probe_detuning_rad_s, float)
    if not np.all(np.isfinite(probe)) or not np.isfinite(coupling_detuning_rad_s):
        raise ValueError("detunings must be finite")
    kp, kc = 2*pi/probe_wavelength_m, 2*pi/coupling_wavelength_m
    k_eff = kp-kc
    d1 = probe[..., None]-kp*velocity
    d2 = probe[..., None]+coupling_detuning_rad_s-k_eff*velocity
    numerator = 0.5j*(gamma_31_rad_s+1j*d2)
    denominator = ((gamma_21_rad_s+1j*d1)*(gamma_31_rad_s+1j*d2)
                   + coupling_rabi_rad_s**2/4)
    return trapezoid((numerator/denominator)*weights, velocity, axis=-1)
