import unittest

from main import main


class JohnSmithDomainTest(unittest.TestCase):
    def test_john_smith_suggests_johnsmi_th(self):
        result = main("John Smith")

        self.assertIn("johnsmi.th", result)


class JaneDoeDomainTest(unittest.TestCase):
    def test_jane_doe_returns_no_matches(self):
        result = main("Jane Doe")

        self.assertEqual('No matches for "Jane Doe" :[', result)


if __name__ == "__main__":
    unittest.main()
