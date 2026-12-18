import numpy as np
from rydberg_research.eit import (
    doppler_averaged_ladder_response,
    ladder_coherence_response,
    maxwell_boltzmann_velocity_grid,
)


def test_stationary_response_is_finite():
    assert np.isfinite(ladder_coherence_response(0.0, 0.0, 2e7, 2e6, 1e5))


def test_coupling_changes_response():
    a = ladder_coherence_response(0.0, 0.0, 0.0, 2e6, 1e5)
    b = ladder_coherence_response(0.0, 0.0, 2e7, 2e6, 1e5)
    assert abs(a - b) > 0


def test_velocity_distribution_normalized():
    velocity, weights = maxwell_boltzmann_velocity_grid(300.0, 2.2e-25)
    assert abs(np.trapz(weights, velocity) - 1.0) < 1e-10


def test_doppler_average_shape_and_finiteness():
    detuning = np.linspace(-1e7, 1e7, 31)
    result = doppler_averaged_ladder_response(
        detuning, 0.0, 2e7, 2e6, 1e5,
        852e-9, 509e-9, 300.0, 2.2e-25, velocity_points=101,
    )
    assert result.shape == detuning.shape
    assert np.all(np.isfinite(result))
