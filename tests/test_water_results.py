import unittest

from water_results import DEMO_SAMPLE, parse_reading


class ParseReadingTests(unittest.TestCase):
    def test_blank_is_not_a_measurement(self):
        self.assertIsNone(parse_reading("   "))

    def test_accepts_user_entered_value_without_conversion(self):
        self.assertEqual(parse_reading("7.10", minimum=0, maximum=14), 7.1)

    def test_rejects_non_numeric_value(self):
        with self.assertRaisesRegex(ValueError, "Enter a number"):
            parse_reading("blue")

    def test_rejects_infinite_value(self):
        with self.assertRaisesRegex(ValueError, "finite"):
            parse_reading("inf")

    def test_enforces_pH_entry_bounds(self):
        with self.assertRaisesRegex(ValueError, "at least 0"):
            parse_reading("-0.1", minimum=0, maximum=14)
        with self.assertRaisesRegex(ValueError, "no greater than 14"):
            parse_reading("14.1", minimum=0, maximum=14)

    def test_nitrate_entry_cannot_be_negative(self):
        with self.assertRaisesRegex(ValueError, "at least 0"):
            parse_reading("-1", minimum=0)


class DemoFixtureTests(unittest.TestCase):
    def test_demo_examples_are_separate_and_have_display_swatches(self):
        self.assertEqual([item["name"] for item in DEMO_SAMPLE], ["pH", "Nitrate"])
        self.assertTrue(all(item["value"] and item["color"].startswith("#") for item in DEMO_SAMPLE))
        self.assertEqual(DEMO_SAMPLE[0]["value"], "7.2")
        self.assertEqual(DEMO_SAMPLE[1]["value"], "2.4")


if __name__ == "__main__":
    unittest.main()
