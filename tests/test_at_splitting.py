from scipy.constants import h

from rydberg_research.at_splitting import peak_field_from_at_splitting, rms_field_from_at_splitting


def test_peak_field_relation():
    d = 2.0e-26
    splitting = 1.0e6
    assert peak_field_from_at_splitting(splitting, d) == h * splitting / d


def test_rms_is_peak_over_sqrt_two():
    d = 2.0e-26
    splitting = 1.0e6
    peak = peak_field_from_at_splitting(splitting, d)
    rms = rms_field_from_at_splitting(splitting, d)
    assert abs(rms * 2**0.5 - peak) < 1e-15
