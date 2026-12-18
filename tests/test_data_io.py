import json
import numpy as np
from rydberg_research.data_io import load_two_column_csv, sha256_file, write_analysis_metadata


def test_csv_import_and_provenance(tmp_path):
    source = tmp_path/"scope.csv"
    source.write_text("time_s,voltage_v\n0,0.1\n1e-6,0.2\n", encoding="utf-8")
    x, y = load_two_column_csv(source, "time_s", "voltage_v")
    assert np.allclose(x, [0, 1e-6])
    assert np.allclose(y, [0.1, 0.2])
    assert len(sha256_file(source)) == 64
    target = write_analysis_metadata(tmp_path/"out"/"metadata.json", {"unit": "V"})
    assert json.loads(target.read_text())["unit"] == "V"
