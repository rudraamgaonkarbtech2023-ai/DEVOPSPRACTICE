"""
================================================================
  test_feedback_form.py  —  Sub Task 4: Selenium Test Cases
  Student Feedback Registration Form
================================================================

  Test Cases:
  TC-01  Check whether the form page opens successfully
  TC-02  Enter valid data and verify successful submission
  TC-03  Leave mandatory fields blank and check error messages
  TC-04  Enter invalid email format and verify validation
  TC-05  Enter invalid mobile number and verify validation
  TC-06  Check whether dropdown selection works properly
  TC-07  Check whether Submit and Reset buttons work correctly

  Prerequisites:
    pip install selenium webdriver-manager
  Run:
    python test_feedback_form.py
================================================================
"""

import os
import time
import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


# ── Absolute path to the HTML file ──────────────────────────
HTML_FILE = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "index.html")
)
FORM_URL = f"file:///{HTML_FILE}"

# ── Valid test data ──────────────────────────────────────────
VALID_DATA = {
    "name":     "Rudra Sharma",
    "email":    "rudra.sharma@college.edu",
    "mobile":   "9876543210",
    "dept":     "cse",
    "gender":   "male",
    "feedback": ("This course has been extremely informative and "
                 "well structured by the faculty members."),
}


# ════════════════════════════════════════════════════════════
class TestFeedbackForm(unittest.TestCase):
    """Selenium test suite for the Student Feedback Registration Form."""

    # ── Set Up ───────────────────────────────────────────────
    @classmethod
    def setUpClass(cls):
        """Launch Chrome (headless) once for all tests."""
        options = Options()
        options.add_argument("--headless")          # run without UI window
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1280,900")

        cls.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options,
        )
        cls.driver.implicitly_wait(5)
        cls.wait = WebDriverWait(cls.driver, 10)
        print(f"\n✅  Browser launched | Form URL: {FORM_URL}\n")

    @classmethod
    def tearDownClass(cls):
        """Quit browser after all tests finish."""
        cls.driver.quit()
        print("\n✅  Browser closed.\n")

    def setUp(self):
        """Navigate to form and wait for it to load before each test."""
        self.driver.get(FORM_URL)
        self.wait.until(
            EC.presence_of_element_located((By.ID, "feedback-form"))
        )
        time.sleep(0.3)   # tiny settle delay for CSS animations

    # ── Helpers ─────────────────────────────────────────────

    def _fill_field(self, field_id: str, value: str):
        """Clear a field and type a value."""
        el = self.driver.find_element(By.ID, field_id)
        el.clear()
        el.send_keys(value)
        el.send_keys("\t")   # trigger blur → validation

    def _error_text(self, error_id: str) -> str:
        """Return trimmed text of an error element."""
        return self.driver.find_element(By.ID, error_id).text.strip()

    def _error_visible(self, error_id: str) -> bool:
        """Return True if the error element has the 'show' class."""
        el = self.driver.find_element(By.ID, error_id)
        return "show" in el.get_attribute("class")

    def _click_submit(self):
        self.driver.find_element(By.ID, "submit-btn").click()
        time.sleep(0.4)   # allow JS to apply error classes

    def _fill_valid_form(self, skip_field: str = None):
        """Fill all fields with valid data, optionally skipping one."""
        fields = {
            "name":  ("student-name",      VALID_DATA["name"]),
            "email": ("email-id",          VALID_DATA["email"]),
            "mobile":("mobile-number",     VALID_DATA["mobile"]),
            "fb":    ("feedback-comments", VALID_DATA["feedback"]),
        }
        for key, (fid, val) in fields.items():
            if skip_field != key:
                self._fill_field(fid, val)

        if skip_field != "dept":
            sel = Select(self.driver.find_element(By.ID, "department"))
            sel.select_by_value(VALID_DATA["dept"])

        if skip_field != "gender":
            self.driver.find_element(
                By.CSS_SELECTOR,
                f'input[name="gender"][value="{VALID_DATA["gender"]}"]'
            ).click()

    # ════════════════════════════════════════════════════════
    # TC-01  Check whether the form page opens successfully
    # ════════════════════════════════════════════════════════
    def test_01_page_opens_successfully(self):
        """Verify the form page title and key elements are present."""
        print("  [TC-01] Checking page opens successfully…")

        # Title check
        self.assertIn(
            "Student Feedback",
            self.driver.title,
            "Page title should contain 'Student Feedback'"
        )

        # Form exists
        form = self.driver.find_element(By.ID, "feedback-form")
        self.assertIsNotNone(form, "Form element must exist on the page")

        # All required fields exist
        for field_id in ["student-name", "email-id", "mobile-number",
                          "department", "feedback-comments"]:
            el = self.driver.find_element(By.ID, field_id)
            self.assertTrue(el.is_displayed(), f"Field '{field_id}' should be visible")

        # Gender radio buttons (3 options)
        radios = self.driver.find_elements(By.CSS_SELECTOR, 'input[name="gender"]')
        self.assertEqual(len(radios), 3, "There should be 3 gender radio options")

        # Submit and Reset buttons
        self.assertTrue(self.driver.find_element(By.ID, "submit-btn").is_displayed())
        self.assertTrue(self.driver.find_element(By.ID, "reset-btn").is_displayed())

        print("  ✅ TC-01 PASSED")

    # ════════════════════════════════════════════════════════
    # TC-02  Enter valid data and verify successful submission
    # ════════════════════════════════════════════════════════
    def test_02_valid_data_successful_submission(self):
        """Fill all fields correctly and assert the success banner appears."""
        print("  [TC-02] Testing valid data and successful submission…")

        self._fill_valid_form()
        self._click_submit()

        banner = self.driver.find_element(By.ID, "success-banner")
        self.assertEqual(
            banner.value_of_css_property("display"),
            "flex",
            "Success banner should be visible after valid submission"
        )
        self.assertIn("Successfully", banner.text)

        print("  ✅ TC-02 PASSED")

    # ════════════════════════════════════════════════════════
    # TC-03  Leave mandatory fields blank → check error messages
    # ════════════════════════════════════════════════════════
    def test_03_blank_fields_show_errors(self):
        """Submit without filling any field; all error messages must appear."""
        print("  [TC-03] Testing blank field error messages…")

        self._click_submit()

        errors = {
            "name-error":     "name",
            "email-error":    "email",
            "mobile-error":   "mobile",
            "dept-error":     "department",
            "gender-error":   "gender",
            "feedback-error": "feedback",
        }
        for err_id, field_label in errors.items():
            self.assertTrue(
                self._error_visible(err_id),
                f"Error for '{field_label}' should be visible when field is blank"
            )

        print("  ✅ TC-03 PASSED")

    # ════════════════════════════════════════════════════════
    # TC-04  Invalid email format → verify validation
    # ════════════════════════════════════════════════════════
    def test_04_invalid_email_format(self):
        """Enter various invalid emails and assert validation triggers."""
        print("  [TC-04] Testing invalid email format validation…")

        invalid_emails = [
            "notanemail",
            "missing@",
            "@nodomain.com",
            "spaces in@email.com",
            "double@@domain.com",
        ]

        for bad_email in invalid_emails:
            self.driver.get(FORM_URL)
            self._fill_field("email-id", bad_email)
            self._click_submit()

            self.assertTrue(
                self._error_visible("email-error"),
                f"Error should show for invalid email: '{bad_email}'"
            )
            err_text = self._error_text("email-error")
            self.assertTrue(
                len(err_text) > 0,
                f"Error message should not be empty for email: '{bad_email}'"
            )

        # Now verify a VALID email clears the error
        self.driver.get(FORM_URL)
        self._fill_field("email-id", VALID_DATA["email"])
        self._click_submit()
        # email error should NOT show (may still fail overall, but email itself valid)
        email_el = self.driver.find_element(By.ID, "email-id")
        self.assertIn(
            "valid", email_el.get_attribute("class"),
            "Valid email field should get 'valid' class after blur"
        )

        print("  ✅ TC-04 PASSED")

    # ════════════════════════════════════════════════════════
    # TC-05  Invalid mobile number → verify validation
    # ════════════════════════════════════════════════════════
    def test_05_invalid_mobile_number(self):
        """Enter invalid mobile numbers and verify error messages."""
        print("  [TC-05] Testing invalid mobile number validation…")

        invalid_mobiles = [
            "12345",          # too short
            "abcdefghij",     # alphabets only
            "123-456-7890",   # with dashes (non-digits)
            "12345678901",    # 11 digits
            "5123456789",     # starts with 5 (invalid Indian number)
        ]

        for bad_mobile in invalid_mobiles:
            self.driver.get(FORM_URL)
            self._fill_field("mobile-number", bad_mobile)
            self._click_submit()

            self.assertTrue(
                self._error_visible("mobile-error"),
                f"Error should show for invalid mobile: '{bad_mobile}'"
            )

        # Valid mobile should pass
        self.driver.get(FORM_URL)
        self._fill_field("mobile-number", VALID_DATA["mobile"])
        mobile_el = self.driver.find_element(By.ID, "mobile-number")
        mobile_el.send_keys("\t")  # trigger blur
        time.sleep(0.3)
        self.assertIn(
            "valid", mobile_el.get_attribute("class"),
            "Valid mobile should get 'valid' CSS class"
        )

        print("  ✅ TC-05 PASSED")

    # ════════════════════════════════════════════════════════
    # TC-06  Check whether dropdown selection works properly
    # ════════════════════════════════════════════════════════
    def test_06_dropdown_department_selection(self):
        """Verify Department dropdown displays options and selection works."""
        print("  [TC-06] Testing department dropdown selection…")

        dept_select = self.driver.find_element(By.ID, "department")
        select_obj  = Select(dept_select)

        # Check all expected options are present
        expected_values = ["", "cse", "it", "ece", "mech", "civil", "eee", "mca", "mba"]
        actual_values   = [opt.get_attribute("value") for opt in select_obj.options]
        for val in expected_values:
            self.assertIn(val, actual_values, f"Option '{val}' should be in dropdown")

        # Select each department and verify it sticks
        for val in expected_values[1:]:   # skip blank placeholder
            select_obj.select_by_value(val)
            self.assertEqual(
                select_obj.first_selected_option.get_attribute("value"),
                val,
                f"Selected value should be '{val}'"
            )

        # Submitting with no department selected should error
        self.driver.get(FORM_URL)
        self._click_submit()
        self.assertTrue(
            self._error_visible("dept-error"),
            "Error should appear when no department is selected"
        )

        print("  ✅ TC-06 PASSED")

    # ════════════════════════════════════════════════════════
    # TC-07  Check Submit and Reset buttons work correctly
    # ════════════════════════════════════════════════════════
    def test_07_submit_and_reset_buttons(self):
        """Verify Submit triggers validation and Reset clears the form."""
        print("  [TC-07] Testing Submit and Reset button behaviour…")

        # ── Submit with empty form ──
        self._click_submit()
        success = self.driver.find_element(By.ID, "success-banner")
        self.assertNotEqual(
            success.value_of_css_property("display"), "flex",
            "Success banner should NOT appear on empty form submission"
        )

        # ── Fill form, then Reset ──
        self._fill_field("student-name", "Test Student")
        self._fill_field("email-id", "test@test.com")
        self._fill_field("mobile-number", "9000000000")

        reset_btn = self.driver.find_element(By.ID, "reset-btn")
        reset_btn.click()
        time.sleep(0.3)

        # Fields should be blank after reset
        self.assertEqual(
            self.driver.find_element(By.ID, "student-name").get_attribute("value"),
            "",
            "Name field should be empty after reset"
        )
        self.assertEqual(
            self.driver.find_element(By.ID, "email-id").get_attribute("value"),
            "",
            "Email field should be empty after reset"
        )

        # ── Submit with complete valid data ──
        self._fill_valid_form()
        self._click_submit()
        banner = self.driver.find_element(By.ID, "success-banner")
        self.assertEqual(
            banner.value_of_css_property("display"),
            "flex",
            "Success banner should appear after valid submission"
        )

        print("  ✅ TC-07 PASSED")


# ════════════════════════════════════════════════════════════
if __name__ == "__main__":
    # Run tests with verbose output
    loader  = unittest.TestLoader()
    suite   = loader.loadTestsFromTestCase(TestFeedbackForm)
    runner  = unittest.TextTestRunner(verbosity=2)
    result  = runner.run(suite)

    # Exit with non-zero code if any test failed (important for Jenkins)
    import sys
    sys.exit(0 if result.wasSuccessful() else 1)
