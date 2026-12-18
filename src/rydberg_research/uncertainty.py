"""First-order uncertainty propagation for ideal AT field inference."""
from math import hypot
from scipy.constants import h


def at_peak_field_with_uncertainty(splitting_hz, splitting_std_hz,
                                   dipole_moment_c_m, dipole_std_c_m):
    """Return peak field and standard uncertainty for independent inputs.

    E = h*Delta_f/|d|. The input uncertainties are standard uncertainties
    (1 sigma); covariance is assumed zero. This does not include model error.
    """
    if splitting_hz <= 0 or dipole_moment_c_m <= 0:
        raise ValueError("splitting and dipole moment must be positive")
    if splitting_std_hz < 0 or dipole_std_c_m < 0:
        raise ValueError("standard uncertainties must be non-negative")
    field = h*splitting_hz/dipole_moment_c_m
    relative = hypot(splitting_std_hz/splitting_hz,
                     dipole_std_c_m/dipole_moment_c_m)
    return field, field*relative
