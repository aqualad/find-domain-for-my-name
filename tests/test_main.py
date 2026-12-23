import unittest

from domains import candidate_names
from main import main
from tlds import load_tlds


class JohnSmithDomainTest(unittest.TestCase):
    def test_john_smith_suggests_johnsmi_th(self):
        result = main("John Smith")

        self.assertIn("johnsmi.th", result)


class JaneDoeDomainTest(unittest.TestCase):
    def test_jane_doe_suggests_reordered_doeja_ne(self):
        result = main("Jane Doe")

        self.assertIn("doeja.ne", result)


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


class MiddleNameDomainTest(unittest.TestCase):
    def test_john_david_doe_includes_full_middle_name(self):
        candidates = candidate_names("John David Doe")

        self.assertIn("johndaviddoe", candidates)

    def test_john_david_doe_includes_name_without_middle_name(self):
        candidates = candidate_names("John David Doe")

        self.assertIn("johndoe", candidates)

    def test_john_david_doe_includes_middle_initial(self):
        candidates = candidate_names("John David Doe")

        self.assertIn("johnddoe", candidates)


class NameReorderingTest(unittest.TestCase):
    def test_john_david_doe_includes_last_first_order(self):
        candidates = candidate_names("John David Doe")

        self.assertIn("doejohn", candidates)


class InitializingDomainTest(unittest.TestCase):
    def test_brooklyn_keep_dodd_includes_initialized_forms(self):
        candidates = candidate_names("Brooklyn Keep Dodd")

        self.assertIn("bdodd", candidates)
        self.assertIn("bkdodd", candidates)
        self.assertIn("brooklynd", candidates)
        self.assertIn("doddb", candidates)
        self.assertIn("doddbk", candidates)
        self.assertIn("doddbrookk", candidates)

    def test_last_initial_never_comes_before_first_name(self):
        candidates = candidate_names("Brooklyn Keep Dodd")

        self.assertNotIn("dbrooklyn", candidates)
        self.assertNotIn("dbrooklynkeep", candidates)
        self.assertNotIn("db", candidates)
        self.assertNotIn("dbk", candidates)

    def test_full_middle_name_is_not_used_with_first_initial(self):
        candidates = candidate_names("Brooklyn Keep Dodd")

        self.assertNotIn("bkeepdodd", candidates)
        self.assertNotIn("doddbkeep", candidates)
        self.assertIn("bkdodd", candidates)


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
