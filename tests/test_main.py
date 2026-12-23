import unittest

from main import main
from tlds import load_tlds


class JohnSmithDomainTest(unittest.TestCase):
    def test_john_smith_suggests_johnsmi_th(self):
        result = main("John Smith")

        self.assertIn("johnsmi.th", result)


class JaneDoeDomainTest(unittest.TestCase):
    def test_jane_doe_returns_no_matches(self):
        result = main("Jane Doe")

        self.assertFalse(result)


class GraceHopperDomainTest(unittest.TestCase):
    def test_grace_hopper_suggests_gracehopp_er(self):
        result = main("Grace Hopper")

        self.assertIn("gracehopp.er", result)


class JayHribarDomainTest(unittest.TestCase):
    def test_jay_hribar_suggests_jayhri_bar(self):
        result = main("Jay Hribar")

        self.assertIn("jayhri.bar", result)

    def test_jay_hribar_suggests_jayhrib_ar(self):
        result = main("Jay Hribar")

        self.assertIn("jayhrib.ar", result)


class AlexanderBoxDomainTest(unittest.TestCase):
    def test_alexander_box_suggests_alexander_box(self):
        result = main("Alexander Box")

        self.assertIn("alexander.box", result)

    def test_alexander_box_suggests_alex_box(self):
        result = main("Alexander Box")

        self.assertIn("alex.box", result)

    def test_alexander_box_suggests_ale_xbox(self):
        result = main("Alexander Box")

        self.assertIn("ale.xbox", result)

    def test_alexander_box_suggests_al_box(self):
        result = main("Alexander Box")

        self.assertIn("al.box", result)


class AlexBoxDomainTest(unittest.TestCase):
    def test_alex_box_suggests_alexander_box(self):
        result = main("Alex Box")

        self.assertIn("alexander.box", result)


class NameNormalizationTest(unittest.TestCase):
    def test_lowercase_name_suggests_johnsmi_th(self):
        result = main("john smith")

        self.assertIn("johnsmi.th", result)

    def test_uppercase_name_suggests_johnsmi_th(self):
        result = main("JOHN SMITH")

        self.assertIn("johnsmi.th", result)

    def test_extra_whitespace_suggests_johnsmi_th(self):
        result = main("  John   Smith  ")

        self.assertIn("johnsmi.th", result)

    def test_hyphenated_name_suggests_johnsmi_th(self):
        result = main("John-Smith")

        self.assertIn("johnsmi.th", result)


class SuggestionFormatTest(unittest.TestCase):
    def test_suggestion_uses_lowercase_name_letters_in_order(self):
        result = main("John Smith")
        matching_lines = [
            line for line in result.splitlines() if line.replace(".", "") == "johnsmith"
        ]
        self.assertTrue(
            matching_lines,
            f'No suggestion made from the letters of "johnsmith" in {result!r}',
        )
        suggestion = matching_lines[0]
        letters = "".join(char for char in suggestion if char.isalpha())

        self.assertEqual("johnsmith", letters)

    def test_suggestion_tld_is_a_valid_tld(self):
        result = main("John Smith")
        tld = result.strip().rsplit(".", 1)[-1]

        self.assertIn(tld, load_tlds())

    def test_john_smith_suggestion_includes_at_sign_and_dot(self):
        result = main("John Smith")

        self.assertIn(".", result)

    def test_at_sign_and_dot_are_placed_in_the_middle(self):
        suggestion = main("John Smith").splitlines()[0]

        self.assertIn(".", suggestion[1:-1])


if __name__ == "__main__":
    unittest.main()
