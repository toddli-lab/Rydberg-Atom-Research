import numpy as np
import pytest
from scipy.integrate import trapezoid
from rydberg_research.eit import (doppler_averaged_ladder_response,
    ladder_coherence_response, maxwell_boltzmann_velocity_grid)


def test_stationary_response_is_finite():
    assert np.isfinite(ladder_coherence_response(0.0, 0.0, 2e7, 2e6, 1e5))


def test_zero_coupling_reduces_to_two_level_response():
    gamma, detuning = 2e6, 3e5
    got = ladder_coherence_response(detuning, 0.0, 0.0, gamma, 1e5)
    assert np.allclose(got, 0.5j/(gamma+1j*detuning))


def test_coupling_suppresses_on_resonance_coherence():
    a = ladder_coherence_response(0.0, 0.0, 0.0, 2e6, 1e5)
    b = ladder_coherence_response(0.0, 0.0, 2e7, 2e6, 1e5)
    assert abs(b) < abs(a)


def test_velocity_distribution_normalized():
    velocity, weights = maxwell_boltzmann_velocity_grid(300.0, 2.2e-25)
    assert abs(trapezoid(weights, velocity)-1) < 1e-10


def test_doppler_average_shape_and_finiteness():
    detuning = np.linspace(-1e7, 1e7, 31)
    result = doppler_averaged_ladder_response(detuning, 0.0, 2e7, 2e6, 1e5,
        852e-9, 509e-9, 300.0, 2.2e-25, velocity_points=101)
    assert result.shape == detuning.shape
    assert np.all(np.isfinite(result))


def test_invalid_parameters_rejected():
    with pytest.raises(ValueError):
        maxwell_boltzmann_velocity_grid(-1.0, 2.2e-25)
    with pytest.raises(ValueError):
        ladder_coherence_response(0.0, 0.0, -1.0, 2e6, 1e5)
