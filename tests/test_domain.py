import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "services" / "api"))
import core

class DomainTests(unittest.TestCase):
    def test_simulation_is_deterministic_for_same_seed(self):
        scenario = core.SEED["scenarios"][0]
        self.assertEqual(core.run_simulation(42, scenario), core.run_simulation(42, scenario))

    def test_blocked_gate_takes_longer_than_normal(self):
        normal = core.run_simulation(7, core.SEED["scenarios"][0])
        blocked = core.run_simulation(7, core.SEED["scenarios"][1])
        self.assertGreater(blocked["evacuation_minutes"], normal["evacuation_minutes"])

    def test_invalid_scenario_with_no_exit_is_rejected(self):
        with self.assertRaises(ValueError):
            core.validate_scenario({"agents": 100, "exits": 1, "blocked_exits": 1})

if __name__ == "__main__":
    unittest.main()
