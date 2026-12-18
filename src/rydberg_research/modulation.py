"""Baseband modulation quality metrics for aligned complex symbols."""
import numpy as np


def rms_evm_percent(reference_symbols, measured_symbols):
    """Return RMS EVM (%) after least-squares complex gain/phase alignment."""
    reference = np.asarray(reference_symbols, dtype=complex)
    measured = np.asarray(measured_symbols, dtype=complex)
    if reference.ndim != 1 or measured.ndim != 1 or reference.size != measured.size or reference.size == 0:
        raise ValueError("symbol arrays must be non-empty 1-D arrays of equal length")
    if not np.all(np.isfinite(reference)) or not np.all(np.isfinite(measured)):
        raise ValueError("symbols must be finite")
    energy = np.vdot(measured, measured).real
    if energy <= 0 or np.vdot(reference, reference).real <= 0:
        raise ValueError("symbol energy must be positive")
    gain = np.vdot(measured, reference)/energy
    error = reference-gain*measured
    return float(100*np.sqrt(np.mean(np.abs(error)**2)/np.mean(np.abs(reference)**2)))


def evm_to_snr_db(evm_percent):
    """Ideal EVM-derived SNR estimate; excludes implementation impairments."""
    if not np.isfinite(evm_percent) or evm_percent <= 0:
        raise ValueError("EVM must be positive and finite")
    return -20*np.log10(evm_percent/100)
