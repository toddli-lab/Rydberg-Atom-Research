"""Field sensitivity, bandwidth and effective-aperture conversions."""
from math import log10
from scipy.constants import epsilon_0, c
ETA0 = 1.0/(epsilon_0*c)


def field_spectral_density_to_power_spectral_density_dbm_hz(
        field_sensitivity_v_m_sqrt_hz, effective_aperture_m2,
        polarization_efficiency=1.0):
    """Convert RMS E-field ASD to equivalent available power ASD in dBm/Hz.

    Assumes a plane wave and a justified effective aperture; physical cell area
    is not automatically the atomic receiver's effective aperture.
    """
    if field_sensitivity_v_m_sqrt_hz <= 0 or effective_aperture_m2 <= 0:
        raise ValueError("field sensitivity and aperture must be positive")
    if not 0 < polarization_efficiency <= 1:
        raise ValueError("polarization_efficiency must be in (0, 1]")
    p_w_hz = (field_sensitivity_v_m_sqrt_hz**2/ETA0
              * effective_aperture_m2*polarization_efficiency)
    return 10*log10(p_w_hz/1e-3)


def equivalent_input_power_dbm(field_sensitivity_v_m_sqrt_hz, effective_aperture_m2,
        noise_bandwidth_hz, polarization_efficiency=1.0):
    """Equivalent integrated input power in dBm over a stated ENBW."""
    if noise_bandwidth_hz <= 0:
        raise ValueError("noise_bandwidth_hz must be positive")
    density = field_spectral_density_to_power_spectral_density_dbm_hz(
        field_sensitivity_v_m_sqrt_hz, effective_aperture_m2, polarization_efficiency)
    return density+10*log10(noise_bandwidth_hz)


def required_effective_aperture_m2(field_sensitivity_v_m_sqrt_hz,
        target_power_dbm_hz, polarization_efficiency=1.0):
    """Aperture required to reach a target equivalent power spectral density."""
    if field_sensitivity_v_m_sqrt_hz <= 0:
        raise ValueError("field sensitivity must be positive")
    if not 0 < polarization_efficiency <= 1:
        raise ValueError("polarization_efficiency must be in (0, 1]")
    target_w_hz = 1e-3*10**(target_power_dbm_hz/10)
    density = field_sensitivity_v_m_sqrt_hz**2/ETA0
    return target_w_hz/(density*polarization_efficiency)
