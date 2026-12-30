import unittest
from decimal import Decimal

from eu_monitor.numbers import extract_candidates, extract_numeric_facts, parse_decimal


class DecimalTests(unittest.TestCase):
    def test_explicit_decimal_separators(self):
        self.assertEqual(parse_decimal("3,5"), Decimal("3.5"))
        self.assertEqual(parse_decimal("3.5"), Decimal("3.5"))
        self.assertEqual(parse_decimal("1.234,56"), Decimal("1234.56"))
        self.assertEqual(parse_decimal("1,234.56"), Decimal("1234.56"))
        self.assertEqual(parse_decimal("1,234,567"), Decimal("1234567"))

    def test_ambiguous_separators_are_rejected(self):
        for raw in ("3,500", "3.500", "1,23,456", "1,2345", "1.2.3"):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                parse_decimal(raw)


class NumericFactTests(unittest.TestCase):
    def test_simple_level_is_source_bound(self):
        result = extract_numeric_facts("The euro area annual inflation rate was 3.7% in November 2026.")
        self.assertEqual(len(result["facts"]), 1)
        self.assertEqual(result["review"], [])
        fact = result["facts"][0]
        self.assertEqual(fact["normalized_value"], "3.7")
        self.assertEqual(fact["geography"], "euro_area")
        self.assertEqual(fact["reference_period"], "November 2026")
        self.assertEqual(fact["metric_type"], "level")

    def test_comma_decimal_and_currency_scaling(self):
        percent = extract_numeric_facts("Annual inflation was 3,7% in November 2026 in the euro area.")
        self.assertEqual(percent["facts"][0]["normalized_value"], "3.7")
        currency = extract_numeric_facts("In January 2026, Finland allocated €1.5 million.")
        self.assertEqual(len(currency["facts"]), 1, currency)
        self.assertEqual(currency["facts"][0]["normalized_value"], "1500000")
        self.assertEqual(currency["facts"][0]["unit"], "EUR")
        self.assertEqual(currency["facts"][0]["geography"], "Finland")

    def test_negative_value_is_preserved(self):
        result = extract_numeric_facts("In January 2026, the balance was -0.5% in Finland.")
        self.assertEqual(result["facts"][0]["normalized_value"], "-0.5")

    def test_respectively_is_quarantined(self):
        result = extract_numeric_facts("In January 2026, rates were 2.0% and 3.0% respectively in the EU.")
        self.assertEqual(result["facts"], [])
        self.assertEqual(len(result["review"]), 2)
        self.assertTrue(all("respectively_mapping_requires_human_review" in item["reasons"] for item in result["review"]))

    def test_month_without_year_is_quarantined(self):
        result = extract_numeric_facts("In October, annual inflation was 3.7% in the euro area.")
        self.assertEqual(result["facts"], [])
        self.assertIn("month_without_explicit_year", result["review"][0]["reasons"])

    def test_multiple_geographies_are_quarantined(self):
        result = extract_numeric_facts("In January 2026, inflation was 3.7% in the EU and Finland.")
        self.assertEqual(result["facts"], [])
        self.assertIn("geography_association_ambiguous", result["review"][0]["reasons"])

    def test_multiple_periods_are_quarantined(self):
        result = extract_numeric_facts("In January 2026 and February 2026, inflation was 3.7% in the EU.")
        self.assertEqual(result["facts"], [])
        self.assertIn("multiple_periods_require_human_mapping", result["review"][0]["reasons"])

    def test_change_direction_is_never_guessed_from_word_order(self):
        result = extract_numeric_facts("Inflation rose by 1 percentage point in 2026 compared with 2025 in the EU.")
        self.assertEqual(result["facts"], [])
        review = result["review"][0]
        self.assertIn("change_period_direction_requires_human_review", review["reasons"])
        self.assertIsNone(review["reference_period"])
        self.assertIsNone(review["comparison_period"])

    def test_vague_period_and_multiple_price_bases_are_quarantined(self):
        vague = extract_numeric_facts("The EU has paid €661 million so far to Finland.")
        self.assertIn("relative_or_vague_period:so far", vague["review"][0]["reasons"])
        bases = extract_numeric_facts("In 2026, EU spending was €2 million in current prices and €1 million in constant prices for Finland.")
        self.assertTrue(all("multiple_price_bases_require_human_mapping" in item["reasons"] for item in bases["review"]))

    def test_basis_points_are_not_silently_converted(self):
        candidates = extract_candidates("Rates rose by 25 basis points.")
        self.assertEqual(candidates[0].unit, "basis_points")
        self.assertEqual(candidates[0].normalized_value, "25")


if __name__ == "__main__":
    unittest.main()
