import unittest
from io import StringIO
from unittest.mock import patch

from domains import candidate_names, compact_name, find_domains, parse_name
from main import main
from nicknames import load_nicknames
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


def suggestion_lines(result):
    """Return domain suggestion lines from a main() result string."""
    return [line for line in result.splitlines() if "." in line and " " not in line]


class SuggestionFormatTest(unittest.TestCase):
    def test_suggestion_uses_lowercase_name_letters_in_order(self):
        result = main("John Smith")
        matching = [
            suggestion
            for suggestion in suggestion_lines(result)
            if suggestion.replace(".", "") == "johnsmith"
        ]
        self.assertTrue(
            matching,
            f'No suggestion made from the letters of "johnsmith" in {result!r}',
        )
        suggestion = matching[0]
        letters = "".join(char for char in suggestion if char.isalpha())

        self.assertEqual("johnsmith", letters)

    def test_suggestion_tld_is_a_valid_tld(self):
        result = main("John Smith")
        suggestions = suggestion_lines(result)
        self.assertTrue(suggestions, f"No domain suggestion found in {result!r}")
        tld = suggestions[0].rsplit(".", 1)[-1]

        self.assertIn(tld, load_tlds())

    def test_john_smith_suggestion_includes_at_sign_and_dot(self):
        result = main("John Smith")
        suggestions = suggestion_lines(result)
        self.assertTrue(suggestions, f"No domain suggestion found in {result!r}")

        self.assertIn(".", suggestions[0])

    def test_at_sign_and_dot_are_placed_in_the_middle(self):
        result = main("John Smith")
        suggestions = suggestion_lines(result)
        self.assertTrue(suggestions, f"No domain suggestion found in {result!r}")

        self.assertIn(".", suggestions[0][1:-1])


class NoMatchDomainTest(unittest.TestCase):
    def test_name_with_no_tld_suffix_returns_no_matches_message(self):
        result = main("Qq Ww")

        self.assertEqual('No matches for "Qq Ww" :[', result)


class NameReorderingRuleTest(unittest.TestCase):
    def test_john_david_doe_includes_last_first_middle_order(self):
        candidates = candidate_names("John David Doe")

        self.assertIn("doejohndavid", candidates)

    def test_middle_name_never_comes_before_first_name(self):
        candidates = candidate_names("John David Doe")

        self.assertNotIn("davidjohndoe", candidates)
        self.assertNotIn("daviddoe", candidates)
        self.assertNotIn("doedavidjohn", candidates)


class CombinedScenarioTest(unittest.TestCase):
    def test_alexander_david_box_includes_nickname_and_middle_name(self):
        candidates = candidate_names("Alexander David Box")

        self.assertIn("alexanderdavidbox", candidates)
        self.assertIn("alexdavidbox", candidates)
        self.assertIn("alexanderdbox", candidates)
        self.assertIn("alexanderbox", candidates)

    def test_alex_box_still_suggests_alex_box_and_ale_xbox(self):
        result = main("Alex Box")

        self.assertIn("alex.box", result)
        self.assertIn("ale.xbox", result)

    def test_two_middle_names_use_combined_initials(self):
        candidates = candidate_names("John David Michael Doe")

        self.assertIn("johndavidmichaeldoe", candidates)
        self.assertIn("johndoe", candidates)
        self.assertIn("johndmdoe", candidates)


class CandidateQualityTest(unittest.TestCase):
    def test_candidate_names_are_unique(self):
        candidates = candidate_names("Alexander Box")

        self.assertEqual(len(candidates), len(set(candidates)))

    def test_find_domains_returns_unique_suggestions(self):
        matches = find_domains("John Smith")

        self.assertEqual(len(matches), len(set(matches)))

    def test_suggestions_keep_a_non_empty_prefix(self):
        matches = find_domains("John Smith")

        self.assertTrue(matches)
        self.assertTrue(all(not match.startswith(".") for match in matches))
        self.assertTrue(all("." in match[1:-1] for match in matches))

    def test_every_suggestion_tld_is_valid(self):
        tlds = load_tlds()
        matches = find_domains("Alexander Box")

        self.assertTrue(matches)
        for match in matches:
            self.assertIn(match.rsplit(".", 1)[-1], tlds)


class NameParsingTest(unittest.TestCase):
    def test_compact_name_strips_spaces_punctuation_and_case(self):
        self.assertEqual("johnsmith", compact_name("  John-Smith  "))

    def test_parse_name_splits_first_middle_and_last(self):
        first, middles, last = parse_name("John David Doe")

        self.assertEqual("john", first)
        self.assertEqual(["david"], middles)
        self.assertEqual("doe", last)

    def test_single_name_is_searched_as_one_candidate(self):
        self.assertEqual(["madonna"], candidate_names("Madonna"))

    def test_hyphenated_name_is_treated_as_one_part(self):
        first, middles, last = parse_name("John-Smith")

        self.assertEqual("johnsmith", first)
        self.assertEqual([], middles)
        self.assertEqual("", last)


class DataLoaderTest(unittest.TestCase):
    def test_load_tlds_includes_known_domains_without_dots(self):
        tlds = load_tlds()

        self.assertIn("th", tlds)
        self.assertIn("bar", tlds)
        self.assertNotIn(".th", tlds)

    def test_load_nicknames_maps_alexander_to_alex(self):
        nicknames = load_nicknames()

        self.assertIn("alex", nicknames["alexander"])
        self.assertIn("al", nicknames["alexander"])


class MainIoTest(unittest.TestCase):
    def test_main_prints_checked_candidate_names(self):
        with patch("sys.stdout", new=StringIO()) as output:
            main("Jay Hribar")

            self.assertIn("Checking jayhribar...", output.getvalue())
            self.assertIn("Checking hribarjay...", output.getvalue())

    def test_blank_name_prompts_for_input(self):
        with patch("builtins.input", return_value="John Smith") as prompt:
            result = main()

        prompt.assert_called_once()
        self.assertIn("johnsmi.th", result)


if __name__ == "__main__":
    unittest.main()
