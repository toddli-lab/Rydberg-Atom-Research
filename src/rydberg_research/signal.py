"""FFT amplitude spectrum utilities for sampled real-valued signals."""

import numpy as np


def amplitude_spectrum(
    samples: np.ndarray,
    sample_rate_hz: float,
    remove_mean: bool = True,
) -> tuple[np.ndarray, np.ndarray]:
    """Return one-sided peak-amplitude spectrum using a Hann window.

    Amplitude is in the same unit as the input samples. Coherent gain is
    corrected. This is not a PSD, dBm spectrum or RBW-equivalent spectrum.
    """
    x = np.asarray(samples, dtype=float)
    if x.ndim != 1 or x.size < 2:
        raise ValueError("samples must be a 1-D array with at least two points")
    if sample_rate_hz <= 0:
        raise ValueError("sample_rate_hz must be positive")
    if not np.all(np.isfinite(x)):
        raise ValueError("samples must be finite")
    if remove_mean:
        x = x - np.mean(x)
    window = np.hanning(x.size)
    coherent_gain = np.mean(window)
    spectrum = np.fft.rfft(x * window)
    amplitude = np.abs(spectrum) / (x.size * coherent_gain)
    if x.size % 2 == 0:
        amplitude[1:-1] *= 2.0
    else:
        amplitude[1:] *= 2.0
    frequency = np.fft.rfftfreq(x.size, d=1.0 / sample_rate_hz)
    return frequency, amplitude
