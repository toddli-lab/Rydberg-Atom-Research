# Experimental configuration record

This is a working reference configuration, not a calibration certificate. Update it whenever the apparatus changes.

## Optical system

| Subsystem | Project note |
|---|---|
| Probe laser | 852 nm Toptica DL pro |
| Coupling laser | 509 nm Toptica DLC TA-SHG pro MOPA-SHG |
| Atomic ladder | Cs 6S1/2 → 6P3/2 → nD5/2 |
| Beam direction | Counter-propagating |
| Probe beam diameter | Approx. 1.5 mm; record diameter convention |
| Probe/coupling powers | Historical note: 3 µW / 90 mW; verify at cell |
| Stabilization | PDH to ultra-stable cavity; AOM power stabilization |

## Detection and acquisition

- Photodetector: APD130AM; verify exact model and gain/bandwidth settings per run.
- Digitizer: TiePie HS6, 16-bit; record actual sample rate, input range and termination.
- Frequency reference: STW-FSJ1-R BeiDou-disciplined rubidium clock; record lock state and distribution path.
- Record detector gain, analog filters, cable type/length, adapters and attenuation.

## Microwave chain

Record source model, frequency, set and measured power, LO and RF frequencies, IF, cable losses at actual frequency, amplifier/mixer/converter model, gain, compression and noise figure, waveguide/horn geometry, polarization, cell position, and whether the field is calibrated at the cell.

Historical cable-loss notes are not universal constants. Re-measure or cite the calibration used for each experiment.

## Run metadata template

Copy and complete this YAML record for each acquisition:

~~~yaml
run_id: YYYYMMDD_topic_001
date_local: ""
operator: ""
atom: Cs-133
cell_id: ""
probe_wavelength_nm: 852
coupling_wavelength_nm: 509
rydberg_state: ""
probe_power_at_cell_uW: null
coupling_power_at_cell_mW: null
beam_geometry: counter-propagating
microwave_frequency_hz: null
microwave_source_power_dbm: null
lo_frequency_hz: null
if_frequency_hz: null
sample_rate_hz: null
record_length_samples: null
window: Hann
averages: null
rbw_or_enbw_hz: null
calibration_reference_plane: ""
cable_loss_db: null
data_file: ""
data_sha256: ""
notes: ""
~~~
