"""Plane-wave power density and effective-aperture conversions."""

from math import log10, pi, sqrt

from scipy.constants import c, epsilon_0

ETA0 = 1.0 / (epsilon_0 * c)


def rms_field_to_power_density_w_m2(field_rms_v_m: float) -> float:
    """Time-averaged plane-wave power density for RMS E field, W/m^2."""
    if field_rms_v_m < 0:
        raise ValueError("field_rms_v_m must be non-negative")
    return field_rms_v_m**2 / ETA0


def effective_aperture_m2(frequency_hz: float, gain_linear: float) -> float:
    """Ideal antenna aperture G*lambda^2/(4*pi), in m^2."""
    if frequency_hz <= 0 or gain_linear <= 0:
        raise ValueError("frequency_hz and gain_linear must be positive")
    wavelength_m = c / frequency_hz
    return gain_linear * wavelength_m**2 / (4.0 * pi)


def received_power_w(
    field_rms_v_m: float,
    aperture_m2: float,
    polarization_efficiency: float = 1.0,
) -> float:
    """Available power estimate under plane-wave and aperture assumptions.

    An atomic sensor effective aperture is not automatically its physical
    cell or beam area. The aperture must be justified for the receiving model.
    """
    if field_rms_v_m < 0 or aperture_m2 < 0:
        raise ValueError("field and aperture must be non-negative")
    if not 0 <= polarization_efficiency <= 1:
        raise ValueError("polarization_efficiency must be in [0, 1]")
    return rms_field_to_power_density_w_m2(field_rms_v_m) * aperture_m2 * polarization_efficiency


def watts_to_dbm(power_w: float) -> float:
    """Convert positive power in watts to dBm."""
    if power_w <= 0:
        raise ValueError("power_w must be positive")
    return 10.0 * log10(power_w / 1e-3)
