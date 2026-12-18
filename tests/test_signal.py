import numpy as np
from rydberg_research.signal import amplitude_spectrum, power_spectral_density


def test_amplitude_spectrum_finds_tone():
    fs, n, tone = 100_000.0, 10_000, 5_000.0
    t = np.arange(n)/fs
    f, a = amplitude_spectrum(0.25*np.cos(2*np.pi*tone*t), fs)
    peak = int(np.argmax(a))
    assert abs(f[peak]-tone) < 1e-9
    assert abs(a[peak]-0.25) < 1e-3


def test_psd_shape_and_nonnegative():
    f, p = power_spectral_density(np.random.default_rng(1).normal(size=4096), 1e6)
    assert f.shape == p.shape
    assert np.all(p >= 0)
