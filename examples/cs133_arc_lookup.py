"""Query ARC for an example Cs-133 Rydberg state."""
from rydberg_research.arc_adapter import Cs133ARC, FineStructureState

arc = Cs133ARC()
state = FineStructureState(n=50, l=2, j=2.5, mj=2.5, label="50D5/2")
print(arc.state_record(state))
