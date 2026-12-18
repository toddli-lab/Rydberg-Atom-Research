"""Convenient aliases for standard SI constants.

Atomic-structure parameters and experimental calibration constants belong in
traceable data records, not in this module.
"""

from math import sqrt

from scipy.constants import c, e, epsilon_0, h, hbar, k, m_e

ETA_0_OHM = 1.0 / (epsilon_0 * c)
RYDBERG_ENERGY_J = h * c * 10973731.568160  # R_infinity * h*c; see CODATA provenance
ELEMENTARY_CHARGE_C = e
ELECTRON_MASS_KG = m_e
BOLTZMANN_CONSTANT_J_K = k
PLANCK_CONSTANT_J_S = h
REDUCED_PLANCK_CONSTANT_J_S = hbar
SPEED_OF_LIGHT_M_S = c
VACUUM_PERMITTIVITY_F_M = epsilon_0
