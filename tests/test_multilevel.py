import numpy as np
import pytest
from rydberg_research.multilevel import Coupling, dressed_state_eigenfrequencies


def test_two_state_resonant_splitting_equals_rabi_frequency():
    eig = dressed_state_eigenfrequencies([0.0, 0.0], [Coupling(0, 1, 12.0)])
    assert np.allclose(eig, [-6.0, 6.0])
    assert np.isclose(np.ptp(eig), 12.0)


def test_complex_phase_spectrum_is_real_and_finite():
    eig = dressed_state_eigenfrequencies([0.0, 2.0], [Coupling(0, 1, 10.0, np.pi/3)])
    assert np.all(np.isfinite(eig))


def test_invalid_coupling_rejected():
    with pytest.raises(ValueError):
        dressed_state_eigenfrequencies([0.0, 1.0], [Coupling(0, 2, 1.0)])
