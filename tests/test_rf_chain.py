import numpy as np
from rydberg_research.rf_chain import RFStage, analyze_rf_chain


def test_rf_chain_gain_and_friis():
    result = analyze_rf_chain(-90, [
        RFStage("cable", -3, 3),
        RFStage("LNA", 20, 1.0, input_p1db_dbm=-10),
        RFStage("mixer", -6, 8),
    ])
    assert np.isclose(result.total_gain_db, 11)
    assert result.cascaded_noise_figure_db > 3
    assert np.isclose(result.output_power_dbm, -79)
    assert result.compression_warnings == ()
