import unittest

from split_bill.core import format_euros, parse_amount, split


class CoreTests(unittest.TestCase):
    def test_parse_amount_with_comma(self) -> None:
        self.assertEqual(parse_amount("12,50"), 1250)

    def test_parse_amount_with_dot(self) -> None:
        self.assertEqual(parse_amount("12.5"), 1250)

    def test_parse_amount_rejects_invalid_decimal(self) -> None:
        with self.assertRaises(ValueError):
            parse_amount("12,501")

    def test_split_exactly(self) -> None:
        self.assertEqual(split(6000, ["Ana", "Luis", "Marta"]), {
            "Ana": 2000,
            "Luis": 2000,
            "Marta": 2000,
        })

    def test_split_distributes_remainder(self) -> None:
        self.assertEqual(split(100, ["Ana", "Luis", "Marta"]), {
            "Ana": 34,
            "Luis": 33,
            "Marta": 33,
        })

    def test_format_euros(self) -> None:
        self.assertEqual(format_euros(1250), "12,50")


if __name__ == "__main__":
    unittest.main()
