import pytest
pytest.importorskip("arc")
from rydberg_research.arc_adapter import FineStructureState


def test_fine_structure_mj_lattice_validation():
    FineStructureState(50, 2, 2.5, 1.5).validate()
    with pytest.raises(ValueError):
        FineStructureState(50, 2, 2.5, 1.0).validate()
