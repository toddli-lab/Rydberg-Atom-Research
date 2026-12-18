"""Synthetic intermediate-frequency tone spectrum example."""

import numpy as np

from rydberg_research.signal import amplitude_spectrum

sample_rate_hz = 2.0e6
duration_s = 0.02
time_s = np.arange(int(sample_rate_hz * duration_s)) / sample_rate_hz
rng = np.random.default_rng(7)
signal_v = 0.02 * np.cos(2 * np.pi * 100e3 * time_s) + 0.002 * rng.normal(size=time_s.size)

frequency_hz, amplitude_v = amplitude_spectrum(signal_v, sample_rate_hz)
peak = int(np.argmax(amplitude_v))
print(f"Peak frequency: {frequency_hz[peak]:.1f} Hz")
print(f"Peak amplitude: {amplitude_v[peak]:.5f} V peak")
