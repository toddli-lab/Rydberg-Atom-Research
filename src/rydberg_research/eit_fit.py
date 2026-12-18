"""Constrained least-squares fitting for stationary ladder-EIT spectra."""
from dataclasses import asdict, dataclass
import numpy as np
from scipy.optimize import least_squares
from .eit import ladder_coherence_response


@dataclass(frozen=True)
class EITFitResult:
    coupling_rabi_rad_s: float
    detuning_offset_rad_s: float
    scale: float
    baseline: float
    residual_rms: float
    r_squared: float
    success: bool
    message: str
    n_points: int

    def to_dict(self):
        return asdict(self)


def fit_stationary_eit_spectrum(detuning_rad_s, measured_signal, gamma_21_rad_s,
        gamma_31_rad_s, *, component="imag", initial_rabi_rad_s=1e7,
        fit_rabi_bounds_rad_s=(1.0, 1e9), fit_offset_bounds_rad_s=None):
    """Fit Rabi frequency, detuning offset, scale and baseline.

    Decay rates are fixed to reduce parameter degeneracy. Frequencies are
    internally normalized to improve optimizer conditioning. component selects
    real or imaginary coherence; establish detector sign before interpretation.
    This is a stationary three-level fit, not a Doppler-broadened OBE fit.
    """
    x, y = np.asarray(detuning_rad_s, float), np.asarray(measured_signal, float)
    if x.ndim != 1 or y.ndim != 1 or x.size != y.size or x.size < 8:
        raise ValueError("inputs must be equal-length 1-D arrays with >= 8 points")
    if not np.all(np.isfinite(x)) or not np.all(np.isfinite(y)):
        raise ValueError("input arrays must be finite")
    if component not in ("real", "imag"):
        raise ValueError("component must be 'real' or 'imag'")
    if (not np.isfinite(gamma_21_rad_s) or not np.isfinite(gamma_31_rad_s)
            or min(gamma_21_rad_s, gamma_31_rad_s) <= 0):
        raise ValueError("decay rates must be positive and finite")
    lo, hi = fit_rabi_bounds_rad_s
    if not (0 < lo < hi and lo <= initial_rabi_rad_s <= hi):
        raise ValueError("invalid Rabi bounds or initial value")
    if fit_offset_bounds_rad_s is None:
        offset_bounds = (-float(np.ptp(x)), float(np.ptp(x)))
    else:
        offset_bounds = fit_offset_bounds_rad_s
    if not offset_bounds[0] <= 0 <= offset_bounds[1] or not offset_bounds[0] < offset_bounds[1]:
        raise ValueError("offset bounds must be ordered and contain initial offset zero")

    frequency_scale = max(float(np.ptp(x)), float(gamma_21_rad_s),
                          float(gamma_31_rad_s), float(hi), 1.0)

    def model(p):
        response = ladder_coherence_response(
            x/frequency_scale+p[1], 0.0, p[0],
            gamma_21_rad_s/frequency_scale, gamma_31_rad_s/frequency_scale)
        part = response.real if component == "real" else response.imag
        return p[2]*part+p[3]

    p0 = np.array([initial_rabi_rad_s/frequency_scale, 0.0,
                   1.0/frequency_scale, np.mean(y)])
    lower = [lo/frequency_scale, offset_bounds[0]/frequency_scale, -np.inf, -np.inf]
    upper = [hi/frequency_scale, offset_bounds[1]/frequency_scale, np.inf, np.inf]
    fit = least_squares(lambda p: model(p)-y, p0, bounds=(lower, upper), x_scale="jac")
    residual = y-model(fit.x)
    ss_res = float(np.sum(residual**2))
    ss_tot = float(np.sum((y-np.mean(y))**2))
    return EITFitResult(float(fit.x[0]*frequency_scale),
        float(fit.x[1]*frequency_scale), float(fit.x[2]*frequency_scale),
        float(fit.x[3]), float(np.sqrt(np.mean(residual**2))),
        1-ss_res/ss_tot if ss_tot else float("nan"), bool(fit.success),
        str(fit.message), int(x.size))
