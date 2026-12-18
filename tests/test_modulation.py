import numpy as np
from rydberg_research.modulation import evm_to_snr_db, rms_evm_percent


def test_evm_is_invariant_to_complex_gain():
    ref = np.array([1+1j, -1+1j, -1-1j, 1-1j])
    measured = ref*(0.7*np.exp(0.4j))
    assert rms_evm_percent(ref, measured) < 1e-10


def test_evm_snr_conversion():
    assert np.isclose(evm_to_snr_db(10.0), 20.0)
