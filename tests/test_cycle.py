from ha_8_1 import HA81

def test_cycle_runs():
    unit = HA81()
    result = unit.run({"x": 1})
    assert result["result"] == "deterministic"
    assert len(result["state"]["trace"]) > 0
