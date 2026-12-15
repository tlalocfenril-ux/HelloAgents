import io
import unittest
from contextlib import redirect_stdout

from split_bill.cli import main


class CliTests(unittest.TestCase):
    def test_main_prints_one_line_per_person(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            exit_code = main(["60", "Ana", "Luis", "Marta"])

        self.assertEqual(exit_code, 0)
        self.assertEqual(
            output.getvalue(),
            "Ana: 20,00\nLuis: 20,00\nMarta: 20,00\n",
        )


if __name__ == "__main__":
    unittest.main()
