from rydberg_research.electromagnetics import (
    effective_aperture_m2,
    received_power_w,
    rms_field_to_power_density_w_m2,
    watts_to_dbm,
)


def test_zero_field():
    assert rms_field_to_power_density_w_m2(0.0) == 0.0


def test_aperture_positive():
    assert effective_aperture_m2(1.5e9, 1.0) > 0


def test_zero_polarization_efficiency():
    assert received_power_w(1.0, 1.0, 0.0) == 0.0


def test_dbm_reference():
    assert abs(watts_to_dbm(1e-3)) < 1e-12
