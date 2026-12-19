import unittest
from unittest.mock import patch

from main import main


class JohnSmithDomainTest(unittest.TestCase):
    def test_john_smith_suggests_johnsmi_th(self):
        with patch("builtins.input", return_value="John Smith"):
            result = main()

        self.assertIn("johnsmi.th", result)


if __name__ == "__main__":
    unittest.main()
