"""Plot a normalized three-level ladder response for illustrative parameters."""
import matplotlib.pyplot as plt
import numpy as np
from rydberg_research.eit import ladder_coherence_response

detuning_hz = np.linspace(-30e6, 30e6, 2001)
response = ladder_coherence_response(
    2 * np.pi * detuning_hz, 0.0, 2 * np.pi * 15e6,
    2 * np.pi * 3e6, 2 * np.pi * 0.2e6,
)
plt.plot(detuning_hz / 1e6, response.imag, label="Imaginary response")
plt.plot(detuning_hz / 1e6, response.real, label="Real response")
plt.xlabel("Probe detuning (MHz)")
plt.ylabel("Normalized coherence response (s)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
