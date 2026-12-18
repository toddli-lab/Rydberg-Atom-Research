"""Optional adapter to ARC for traceable Cs-133 atomic data."""
from __future__ import annotations
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from scipy.constants import physical_constants

try:
    from arc import Caesium
except ImportError as exc:
    raise ImportError('ARC is optional. Install with pip install -e ".[arc]".') from exc

BOHR_RADIUS_M = physical_constants["Bohr radius"][0]
ELEMENTARY_CHARGE_C = physical_constants["elementary charge"][0]
ATOMIC_DIPOLE_C_M = BOHR_RADIUS_M*ELEMENTARY_CHARGE_C
EV_TO_J = physical_constants["electron volt"][0]


@dataclass(frozen=True)
class FineStructureState:
    n: int
    l: int
    j: float
    mj: float | None = None
    label: str = ""

    def validate(self) -> None:
        if not isinstance(self.n, int) or not isinstance(self.l, int):
            raise ValueError("n and l must be integers")
        if self.n < 1 or self.l < 0 or self.l >= self.n:
            raise ValueError("Require n >= 1 and 0 <= l < n")
        if not (self.j == self.l-0.5 or self.j == self.l+0.5) or self.j <= 0:
            raise ValueError("j must be an allowed positive l +/- 1/2 value")
        if self.mj is not None:
            if (not abs(self.mj) <= self.j
                or abs((self.j-abs(self.mj))-round(self.j-abs(self.mj))) > 1e-9):
                raise ValueError("mj must run from -j to +j in integer steps")


class Cs133ARC:
    """Small wrapper around ARC's Caesium model."""

    def __init__(self, prefer_quantum_defects: bool = True):
        self.atom = Caesium(preferQuantumDefects=prefer_quantum_defects)

    def state_record(self, state: FineStructureState) -> dict:
        state.validate()
        energy_ev = float(self.atom.getEnergy(state.n, state.l, state.j))
        return {
            **asdict(state), "atom": "Cs-133",
            "energy_relative_to_ionization_ev": energy_ev,
            "energy_relative_to_ionization_j": energy_ev*EV_TO_J,
            "quantum_defect": float(self.atom.getQuantumDefect(state.n, state.l, state.j)),
            "backend": "ARC Caesium",
            "retrieved_utc": datetime.now(timezone.utc).isoformat(),
        }

    def dipole_matrix_element_c_m(self, initial: FineStructureState,
                                  final: FineStructureState, q: int) -> float:
        """Return absolute Zeeman-resolved dipole matrix element in C m."""
        initial.validate()
        final.validate()
        if initial.mj is None or final.mj is None:
            raise ValueError("Both states must specify mj")
        if q not in (-1, 0, 1):
            raise ValueError("q must be -1, 0 or +1")
        value = self.atom.getDipoleMatrixElement(
            initial.n, initial.l, initial.j, initial.mj,
            final.n, final.l, final.j, final.mj, q)
        return abs(float(value))*ATOMIC_DIPOLE_C_M
