"""Analyze a uniformly sampled two-column oscilloscope CSV export."""
import argparse
import csv
from pathlib import Path
import numpy as np
from rydberg_research.data_io import load_two_column_csv, sha256_file, write_analysis_metadata
from rydberg_research.signal import amplitude_spectrum, power_spectral_density


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_csv", type=Path)
    parser.add_argument("--time-column", required=True)
    parser.add_argument("--signal-column", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--uniformity-tolerance", type=float, default=1e-3)
    args = parser.parse_args()
    time_s, signal = load_two_column_csv(args.input_csv, args.time_column, args.signal_column)
    intervals = np.diff(time_s)
    if np.any(intervals <= 0):
        raise ValueError("time column must be strictly increasing")
    dt = float(np.median(intervals))
    deviation = float(np.max(np.abs(intervals-dt))/dt)
    if deviation > args.uniformity_tolerance:
        raise ValueError(f"sampling is not uniform: relative deviation={deviation:.3g}")
    fs = 1.0/dt
    frequency, amplitude = amplitude_spectrum(signal, fs)
    _, psd = power_spectral_density(signal, fs)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["frequency_hz", "amplitude_peak_input_unit", "psd_input_unit2_per_hz"])
        writer.writerows(zip(frequency, amplitude, psd))
    metadata = {
        "source_file": str(args.input_csv), "source_sha256": sha256_file(args.input_csv),
        "time_column": args.time_column, "signal_column": args.signal_column,
        "sample_rate_hz": fs, "sample_count": int(signal.size),
        "record_duration_s": float(time_s[-1]-time_s[0]+dt),
        "max_relative_sample_interval_deviation": deviation, "window": "Hann",
        "amplitude_definition": "one-sided peak amplitude with coherent-gain correction",
        "psd_definition": "one-sided modified periodogram", "output_file": str(args.output),
    }
    write_analysis_metadata(args.output.with_suffix(".metadata.json"), metadata)
    print(f"Saved {args.output} and metadata sidecar")


if __name__ == "__main__":
    main()
