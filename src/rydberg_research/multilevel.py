"""Explicit rotating-frame dressed-state Hamiltonian utilities."""
from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class Coupling:
    """Coherent coupling; Rabi frequency is in Hz."""
    state_i: int
    state_j: int
    rabi_hz: float
    phase_rad: float = 0.0


def dressed_state_eigenfrequencies(detunings_hz, couplings):
    """Return sorted eigenfrequencies of a user-defined rotating-frame model.

    Diagonal entries are user-supplied rotating-frame energies in Hz;
    H_ij=Omega*exp(i*phase)/2. No Cs basis or selection rules are inferred.
    """
    diagonal = np.asarray(detunings_hz, dtype=float)
    if diagonal.ndim != 1 or diagonal.size < 2 or not np.all(np.isfinite(diagonal)):
        raise ValueError("detunings_hz must be a finite 1-D array with >= 2 states")
    hamiltonian = np.diag(diagonal.astype(complex))
    for item in couplings:
        i, j = item.state_i, item.state_j
        if i == j or not (0 <= i < diagonal.size and 0 <= j < diagonal.size):
            raise ValueError("coupling indices must be distinct valid state indices")
        if not np.isfinite(item.rabi_hz) or item.rabi_hz < 0 or not np.isfinite(item.phase_rad):
            raise ValueError("Rabi frequency and phase must be finite; Rabi >= 0")
        value = 0.5*item.rabi_hz*np.exp(1j*item.phase_rad)
        hamiltonian[i, j] += value
        hamiltonian[j, i] += np.conjugate(value)
    return np.linalg.eigvalsh(hamiltonian).real
