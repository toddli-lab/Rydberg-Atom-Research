"""FFT amplitude and power-spectral-density utilities."""
import numpy as np


def amplitude_spectrum(samples, sample_rate_hz, remove_mean=True):
    """Return one-sided Hann-window peak amplitude; units match input samples.

    This is not a PSD, dBm spectrum or RBW-equivalent spectrum.
    """
    x = np.asarray(samples, dtype=float)
    if x.ndim != 1 or x.size < 2 or not np.all(np.isfinite(x)):
        raise ValueError("samples must be a finite 1-D array with >= 2 points")
    if not np.isfinite(sample_rate_hz) or sample_rate_hz <= 0:
        raise ValueError("sample_rate_hz must be positive and finite")
    if remove_mean:
        x = x-np.mean(x)
    window = np.hanning(x.size)
    spectrum = np.fft.rfft(x*window)
    amplitude = np.abs(spectrum)/(x.size*np.mean(window))
    if x.size % 2 == 0:
        amplitude[1:-1] *= 2
    else:
        amplitude[1:] *= 2
    return np.fft.rfftfreq(x.size, 1/sample_rate_hz), amplitude


def power_spectral_density(samples, sample_rate_hz, remove_mean=True):
    """Return one-sided modified-periodogram PSD in input_unit^2/Hz."""
    x = np.asarray(samples, dtype=float)
    if x.ndim != 1 or x.size < 2 or not np.all(np.isfinite(x)):
        raise ValueError("samples must be a finite 1-D array with >= 2 points")
    if not np.isfinite(sample_rate_hz) or sample_rate_hz <= 0:
        raise ValueError("sample_rate_hz must be positive and finite")
    if remove_mean:
        x = x-np.mean(x)
    window = np.hanning(x.size)
    spectrum = np.fft.rfft(x*window)
    psd = np.abs(spectrum)**2/(sample_rate_hz*np.sum(window**2))
    if x.size % 2 == 0:
        psd[1:-1] *= 2
    else:
        psd[1:] *= 2
    return np.fft.rfftfreq(x.size, 1/sample_rate_hz), psd
