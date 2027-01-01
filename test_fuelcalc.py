import unittest

from fuelcalc import calculate_consumption, parse_decimal


class FuelCalcTests(unittest.TestCase):
    def test_basic_calculation(self):
        self.assertAlmostEqual(calculate_consumption(50, 20, 10, 200), 30.0)

    def test_real_trip_example(self):
        self.assertAlmostEqual(calculate_consumption(287, 1100, 700, 1500), 45.8)

    def test_multiple_refuelling_stops(self):
        self.assertAlmostEqual(
            calculate_consumption(287, [200, 300, 200, 400], 700, 1500),
            45.8,
        )

    def test_empty_refuelling_list(self):
        self.assertAlmostEqual(calculate_consumption(50, [], 10, 200), 20.0)

    def test_zero_distance_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate_consumption(50, 0, 10, 0)

    def test_negative_values_are_rejected(self):
        with self.assertRaises(ValueError):
            calculate_consumption(50, -1, 10, 100)

    def test_negative_item_in_refuelling_list_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate_consumption(50, [10, -1], 10, 100)

    def test_remaining_fuel_cannot_exceed_available_fuel(self):
        with self.assertRaises(ValueError):
            calculate_consumption(10, 5, 20, 100)

    def test_nan_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate_consumption(float("nan"), 0, 0, 100)

    def test_infinity_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate_consumption(10, float("inf"), 0, 100)

    def test_decimal_comma_is_supported(self):
        self.assertEqual(parse_decimal("45,8"), 45.8)

    def test_empty_decimal_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_decimal("  ")


if __name__ == "__main__":
    unittest.main()
