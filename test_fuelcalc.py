import unittest

from fuelcalc import calculate_consumption


class FuelCalcTests(unittest.TestCase):
    def test_basic_calculation(self):
        self.assertAlmostEqual(calculate_consumption(50, 20, 10, 200), 30.0)

    def test_real_trip_example(self):
        # (287 L + 1100 L refuelled - 700 L remaining) / 1500 km * 100
        self.assertAlmostEqual(calculate_consumption(287, 1100, 700, 1500), 45.8)

    def test_zero_distance_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate_consumption(50, 0, 10, 0)

    def test_negative_values_are_rejected(self):
        with self.assertRaises(ValueError):
            calculate_consumption(50, -1, 10, 100)

    def test_remaining_fuel_cannot_exceed_available_fuel(self):
        with self.assertRaises(ValueError):
            calculate_consumption(10, 5, 20, 100)


if __name__ == "__main__":
    unittest.main()
