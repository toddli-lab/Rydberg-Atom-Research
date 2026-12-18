from rydberg_research.atomic import RydbergLevel, rydberg_transition_frequency_hz


def test_effective_principal_quantum_number():
    level = RydbergLevel(n=50, quantum_defect=2.0, label="50D")
    assert level.effective_n == 48.0


def test_binding_energy_decreases_with_n():
    low_n = RydbergLevel(n=30, quantum_defect=2.0)
    high_n = RydbergLevel(n=50, quantum_defect=2.0)
    assert high_n.binding_energy_j < low_n.binding_energy_j


def test_transition_frequency_is_nonnegative():
    a = RydbergLevel(n=40, quantum_defect=2.0)
    b = RydbergLevel(n=50, quantum_defect=2.0)
    assert rydberg_transition_frequency_hz(a, b) > 0
