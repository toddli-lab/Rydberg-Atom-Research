import numpy as np
from rydberg_research.uncertainty import at_peak_field_with_uncertainty


def test_at_uncertainty_scales_with_relative_input_errors():
    field, std = at_peak_field_with_uncertainty(1e6, 1e4, 1e-29, 1e-31)
    assert field > 0
    assert np.isclose(std/field, np.sqrt(0.01**2+0.01**2))
