import numpy as np
from rydberg_research.receiver import (equivalent_input_power_dbm,
    field_spectral_density_to_power_spectral_density_dbm_hz,
    required_effective_aperture_m2)


def test_aperture_inverse_consistency():
    field, aperture = 20e-9, 0.01
    p = field_spectral_density_to_power_spectral_density_dbm_hz(field, aperture)
    assert np.isclose(required_effective_aperture_m2(field, p), aperture)


def test_bandwidth_adds_ten_log_bandwidth():
    p1 = equivalent_input_power_dbm(1e-9, 1e-3, 1.0)
    p2 = equivalent_input_power_dbm(1e-9, 1e-3, 1000.0)
    assert np.isclose(p2-p1, 30.0)
