import unittest

from energy_monitor import (
    calculate_energy_financials
)


class TestEnergy(unittest.TestCase):

    def test_discount_applied(self):
        devices = [
            {
                "id": "M01",
                "location": "A",
                "old_index": 0,
                "new_index": 60000,
                "status": "Normal"
            }
        ]

        result = calculate_energy_financials(
            devices
        )

        self.assertEqual(
            result,
            (60000, 3, 174600000)
        )

    def test_no_discount(self):
        devices = [
            {
                "id": "M01",
                "location": "A",
                "old_index": 0,
                "new_index": 10000,
                "status": "Normal"
            }
        ]

        result = calculate_energy_financials(
            devices
        )

        self.assertEqual(
            result,
            (10000, 0, 30000000)
        )

    def test_empty_devices(self):
        result = calculate_energy_financials(
            []
        )

        self.assertEqual(
            result,
            (0, 0, 0)
        )


if __name__ == "__main__":
    unittest.main()