import unittest

from main import main


class JohnSmithDomainTest(unittest.TestCase):
    def test_john_smith_suggests_johnsmi_th(self):
        result = main("John Smith")

        self.assertIn("johnsmi.th", result)


if __name__ == "__main__":
    unittest.main()
