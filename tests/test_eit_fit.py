import numpy as np
from rydberg_research.eit import ladder_coherence_response
from rydberg_research.eit_fit import fit_stationary_eit_spectrum


def test_stationary_eit_fit_recovers_synthetic_rabi():
    x = np.linspace(-8e7, 8e7, 501)
    gamma1, gamma2, omega = 2e6, 5e5, 3.5e7
    response = ladder_coherence_response(x+1.2e6, 0.0, omega, gamma1, gamma2)
    y = -2.3*response.imag+0.17
    result = fit_stationary_eit_spectrum(x, y, gamma1, gamma2,
        initial_rabi_rad_s=2.8e7, fit_rabi_bounds_rad_s=(1e6, 8e7))
    assert result.success
    assert abs(result.coupling_rabi_rad_s/omega-1) < 1e-3
    assert abs(result.detuning_offset_rad_s-1.2e6) < 1e3
    assert result.r_squared > 0.999999
