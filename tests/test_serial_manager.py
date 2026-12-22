import unittest

from hardware.serial_manager import parse_telemetry, roll_to_axis


class TelemetryTests(unittest.TestCase):
    def test_reads_roll_and_ignores_pitch_and_button_values(self) -> None:
        self.assertEqual(parse_telemetry("T:-125,80,0"), -125)
        self.assertEqual(parse_telemetry("T:230,-900,1"), 230)
        self.assertEqual(parse_telemetry("T:-40,ignored,ignored"), -40)

    def test_rejects_malformed_or_unrelated_messages(self) -> None:
        for message in ("T:1,2", "X:1,2,3", "T:a,2,3", "", "T:1,2,3,4"):
            with self.subTest(message=message):
                self.assertIsNone(parse_telemetry(message))

    def test_dead_zone_direction_and_saturation(self) -> None:
        self.assertEqual(roll_to_axis(10, 18, 350, 1.0), 0.0)
        self.assertLess(roll_to_axis(-100, 18, 350, 1.0), 0.0)
        self.assertGreater(roll_to_axis(100, 18, 350, 1.0), 0.0)
        self.assertEqual(roll_to_axis(900, 18, 350, 2.0), 1.0)


if __name__ == "__main__":
    unittest.main()
