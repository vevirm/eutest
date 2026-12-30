import unittest

from eu_monitor.matching import (
    context_matches,
    find_phrase,
    group_matches,
    groups_match_in_text,
    groups_present,
    matched_sentence_quotes,
)


class PhraseMatchingTests(unittest.TestCase):
    def test_phrase_boundaries_case_and_whitespace(self):
        text = "The nis2   directive is not XNIS2 or NIS2024."
        matches = find_phrase(text, "NIS2 directive", "title")
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0].text, "nis2   directive")
        self.assertEqual(find_phrase(text, "NIS2", "title")[0].start, 4)

    def test_every_group_is_required(self):
        fields = {"title": "Moldova funding", "summary": "No disbursement is mentioned."}
        matched, _ = group_matches(fields, [["Moldova"], ["disbursed"]])
        self.assertFalse(matched)
        matched, per_group = group_matches(fields, [["Moldova"], ["funding"]])
        self.assertTrue(matched)
        self.assertEqual(len(per_group), 2)

    def test_complete_sentence_is_preferred_over_partial_matches(self):
        fields = {
            "title": "Moldova funding",
            "summary": "Moldova was mentioned. Moldova disbursed funds. Another Moldova sentence.",
        }
        quotes, all_in_one, truncated = matched_sentence_quotes(fields, [["Moldova"], ["disbursed"]])
        self.assertTrue(all_in_one)
        self.assertFalse(truncated)
        self.assertEqual(len(quotes), 1)
        self.assertEqual(quotes[0]["quote"], "Moldova disbursed funds.")
        self.assertTrue(quotes[0]["all_required_groups_in_quote"])
        self.assertTrue(quotes[0]["source_substring_verified"])
        self.assertIn(quotes[0]["quote"], fields[quotes[0]["field"]])

    def test_partial_quotes_are_retained_for_review_when_no_sentence_is_complete(self):
        fields = {"title": "Moldova funding", "summary": "Disbursed funding was announced."}
        quotes, all_in_one, _ = matched_sentence_quotes(fields, [["Moldova"], ["disbursed"]])
        self.assertFalse(all_in_one)
        self.assertEqual({quote["field"] for quote in quotes}, {"title", "summary"})
        self.assertTrue(all(not quote["all_required_groups_in_quote"] for quote in quotes))

    def test_groups_can_match_across_fields_but_not_be_called_same_sentence(self):
        fields = {"title": "Moldova", "summary": "Disbursed funding."}
        all_match, _ = group_matches(fields, [["Moldova"], ["disbursed"]])
        self.assertTrue(all_match)
        same_title, _ = groups_match_in_text(fields["title"], "title", [["Moldova"], ["disbursed"]])
        self.assertFalse(same_title)

    def test_fast_prefilter_has_the_same_group_semantics(self):
        fields = {"title": "Moldova   funding", "summary": "Disbursed funding was announced."}
        groups = [["Moldova funding"], ["disbursed"]]
        self.assertTrue(groups_present(fields, groups))
        self.assertEqual(groups_present(fields, groups), group_matches(fields, groups)[0])
        self.assertFalse(groups_present(fields, [["Moldova funding"], ["missing"]]))
        self.assertFalse(groups_present({"title": "XNIS2"}, [["NIS2"]]))

    def test_european_context_does_not_stem_europe_to_european(self):
        self.assertEqual(context_matches({"title": "European innovation policy"}), [])
        self.assertTrue(context_matches({"title": "Innovation in Finland"}))
        self.assertTrue(context_matches({"title": "Innovation in Europe"}))


if __name__ == "__main__":
    unittest.main()
