"""Atomic energy helpers requiring user-supplied quantum defects."""

from __future__ import annotations

from dataclasses import dataclass

from scipy.constants import h, physical_constants

RYDBERG_ENERGY_J = physical_constants["Rydberg constant times hc in eV"][0] * 1.602176634e-19


@dataclass(frozen=True)
class RydbergLevel:
    """Rydberg level described by an effective principal quantum number.

    quantum_defect must be supplied for the atom, orbital and fine-structure
    state of interest. The helper does not invent a Cs parameter.
    """

    n: int
    quantum_defect: float
    label: str = ""

    @property
    def effective_n(self) -> float:
        value = self.n - self.quantum_defect
        if value <= 0:
            raise ValueError("n - quantum_defect must be positive")
        return value

    @property
    def binding_energy_j(self) -> float:
        """Positive binding energy relative to ionization limit, in joules."""
        return RYDBERG_ENERGY_J / self.effective_n**2

    @property
    def binding_frequency_hz(self) -> float:
        """Binding energy divided by Planck constant, in Hz."""
        return self.binding_energy_j / h


def rydberg_transition_frequency_hz(lower: RydbergLevel, upper: RydbergLevel) -> float:
    """Approximate absolute transition frequency between two Rydberg levels.

    This quantum-defect approximation omits fine/hyperfine structure beyond
    the supplied defects, core-polarization corrections, external-field
    mixing and other state-dependent corrections.
    """
    return abs(upper.binding_energy_j - lower.binding_energy_j) / h
