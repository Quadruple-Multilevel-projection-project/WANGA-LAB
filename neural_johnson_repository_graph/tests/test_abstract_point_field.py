import importlib.util
import sys
from pathlib import Path
import unittest

MODULE = Path(__file__).resolve().parents[1] / "geometry" / "abstract_point_field.py"
spec = importlib.util.spec_from_file_location("abstract_point_field", MODULE)
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


class AbstractPointFieldTests(unittest.TestCase):
    def test_360_wraps_to_zero_without_creating_duplicate_direction(self):
        a = mod.PointAddress(360.0, 0.5)
        b = mod.PointAddress(0.0, 0.5)
        self.assertEqual(a.normalized().theta_deg, 0.0)
        self.assertEqual(a.stable_id(), b.stable_id())

    def test_negative_angle_normalizes_into_full_circle(self):
        self.assertEqual(mod.PointAddress(-90.0, 1.0).normalized().theta_deg, 270.0)

    def test_radial_boundaries_are_inclusive(self):
        self.assertEqual(mod.PointAddress(10.0, 0.0).normalized().rho, 0.0)
        self.assertEqual(mod.PointAddress(10.0, 1.0).normalized().rho, 1.0)

    def test_invalid_radius_is_rejected(self):
        with self.assertRaises(ValueError):
            mod.PointAddress(10.0, 1.01).normalized()

    def test_precision_changes_address_identity(self):
        point = mod.PointAddress(12.345678, 0.123456)
        self.assertNotEqual(point.stable_id(precision=2), point.stable_id(precision=6))

    def test_unknown_is_preserved_and_defaults_to_abstain(self):
        record = mod.PointAddress(45, 0.25).to_record()
        self.assertEqual(record["truth_status"], "UNKNOWN")
        self.assertEqual(record["operational_state"], "ABSTAIN")
        self.assertEqual(record["source_refs"], [])

    def test_graph_node_refs_are_preserved(self):
        record = mod.PointAddress(90, 0.75).to_record(graph_node_refs=["repo:abc"])
        self.assertEqual(record["graph_node_refs"], ["repo:abc"])

    def test_cartesian_projection_is_display_only(self):
        x, y = mod.polar_to_cartesian(mod.PointAddress(0, 1))
        self.assertAlmostEqual(x, 1.0)
        self.assertAlmostEqual(y, 0.0)


if __name__ == "__main__":
    unittest.main()
