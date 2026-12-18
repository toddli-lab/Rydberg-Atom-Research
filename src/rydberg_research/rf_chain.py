"""Cascaded RF gain, noise figure and compression bookkeeping."""
from dataclasses import dataclass
from math import log10


@dataclass(frozen=True)
class RFStage:
    name: str
    gain_db: float
    noise_figure_db: float
    input_p1db_dbm: float | None = None


@dataclass(frozen=True)
class RFChainResult:
    total_gain_db: float
    cascaded_noise_figure_db: float
    output_power_dbm: float
    compression_warnings: tuple[str, ...]


def analyze_rf_chain(input_power_dbm: float, stages: list[RFStage]) -> RFChainResult:
    """Apply Friis' formula and track stage input levels.

    Passive losses should be represented by negative gain and a noise figure
    equal to the loss in dB at the assumed reference temperature.
    """
    if not stages:
        raise ValueError("at least one RF stage is required")
    gain_before = 1.0
    total_gain_db = 0.0
    noise_factor = 0.0
    warnings = []
    level = float(input_power_dbm)
    for stage in stages:
        if stage.noise_figure_db < 0:
            raise ValueError("noise figure in dB cannot be negative")
        if stage.input_p1db_dbm is not None and level >= stage.input_p1db_dbm:
            warnings.append(f"{stage.name}: input {level:.2f} dBm >= input P1dB")
        f = 10**(stage.noise_figure_db/10)
        noise_factor += (f-1)/gain_before
        gain_linear = 10**(stage.gain_db/10)
        gain_before *= gain_linear
        total_gain_db += stage.gain_db
        level += stage.gain_db
    return RFChainResult(total_gain_db, 10*log10(1+noise_factor),
                         level, tuple(warnings))
