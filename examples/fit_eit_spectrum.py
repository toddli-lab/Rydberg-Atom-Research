"""Synthetic demonstration of stationary EIT parameter fitting."""
import numpy as np
from rydberg_research.eit import ladder_coherence_response
from rydberg_research.eit_fit import fit_stationary_eit_spectrum

detuning = np.linspace(-8e7, 8e7, 501)
gamma_21, gamma_31, true_rabi = 2e6, 5e5, 3.5e7
response = ladder_coherence_response(detuning+1.2e6, 0.0, true_rabi, gamma_21, gamma_31)
measured = -2.3*response.imag+0.17
fit = fit_stationary_eit_spectrum(detuning, measured, gamma_21, gamma_31,
    initial_rabi_rad_s=2.8e7, fit_rabi_bounds_rad_s=(1e6, 8e7))
print(fit.to_dict())
