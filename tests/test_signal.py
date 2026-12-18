import numpy as np

from rydberg_research.signal import amplitude_spectrum


def test_amplitude_spectrum_finds_tone():
    fs = 100_000.0
    n = 10_000
    tone_hz = 5_000.0
    time_s = np.arange(n) / fs
    samples = 0.25 * np.cos(2 * np.pi * tone_hz * time_s)
    frequency, amplitude = amplitude_spectrum(samples, fs)
    peak = int(np.argmax(amplitude))
    assert abs(frequency[peak] - tone_hz) < 1e-9
    assert abs(amplitude[peak] - 0.25) < 1e-3
