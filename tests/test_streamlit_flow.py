from pathlib import Path
import unittest

from streamlit.testing.v1 import AppTest


APP = Path(__file__).resolve().parents[1] / "streamlit_app.py"


def click_button(at, prefix):
    button = next(item for item in at.button if item.label.startswith(prefix))
    button.click().run()


def open_results(profile):
    at = AppTest.from_file(str(APP), default_timeout=30).run()
    at.radio[0].set_value(profile).run()
    click_button(at, "Start the sampling guide")
    for box in at.checkbox:
        if not box.label.startswith("I choose to add"):
            box.set_value(True)
    at.run()
    click_button(at, "Continue to photo & upload")
    click_button(at, "Continue to results")
    return at


class GuidedInterfaceTests(unittest.TestCase):
    def test_welcome_and_preparation_gate(self):
        at = AppTest.from_file(str(APP), default_timeout=30).run()
        self.assertFalse(at.exception)
        self.assertEqual(at.radio[0].value, "Public user")
        click_button(at, "Start the sampling guide")
        self.assertTrue(next(button for button in at.button if button.label.startswith("Continue to photo & upload")).disabled)
        for box in at.checkbox:
            if not box.label.startswith("I choose to add"):
                box.set_value(True)
        at.run()
        self.assertFalse(next(button for button in at.button if button.label.startswith("Continue to photo & upload")).disabled)
        click_button(at, "Continue to photo & upload")
        self.assertEqual(at.session_state["page"], "capture")
        self.assertFalse(at.exception)

    def test_public_view_explains_user_entered_values_and_demo_boundary(self):
        at = open_results("Public user")
        at.text_input[0].set_value("7.1")
        at.text_input[1].set_value("3.6")
        at.run()
        rendered = "\n".join(item.value for item in [*at.markdown, *at.caption])
        self.assertIn("DEMO EXAMPLE", rendered)
        self.assertIn("You entered **7.1** for pH", rendered)
        self.assertIn("You entered **3.6", rendered)
        self.assertIn("cannot tell you whether the water is safe to drink", rendered)
        self.assertIn("Planned channel", rendered)
        self.assertFalse(at.exception)

    def test_researcher_view_labels_raw_entries_and_keeps_copper_unavailable(self):
        at = open_results("Field researcher")
        at.text_input[0].set_value("6.9")
        at.text_input[1].set_value("12")
        at.run()
        rendered = "\n".join(item.value for item in [*at.markdown, *at.caption])
        self.assertIn("**pH:** `6.9` unitless — entered by you", rendered)
        self.assertIn("**Nitrate:** `12` mg/L as NO₃⁻ — entered by you", rendered)
        self.assertIn("no copper value or estimate is available", rendered)
        self.assertFalse(at.exception)


if __name__ == "__main__":
    unittest.main()
