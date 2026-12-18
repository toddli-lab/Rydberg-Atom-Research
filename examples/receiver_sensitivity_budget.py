"""Illustrative field-ASD to equivalent receiver power calculation."""
from rydberg_research.receiver import equivalent_input_power_dbm

# Illustrative assumptions only: replace effective aperture and ENBW with
# experimentally justified/calibrated values before reporting a result.
field_asd = 20e-9
effective_aperture = 1e-3
equivalent_noise_bandwidth = 3e3
print("Equivalent input power (dBm):", equivalent_input_power_dbm(
    field_asd, effective_aperture, equivalent_noise_bandwidth))
