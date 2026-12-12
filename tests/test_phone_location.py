import unittest

from phone_location import PhoneLocationAgent, PhoneNumberLocationTool


class PhoneLocationTests(unittest.TestCase):
    def test_lookup_reports_numbering_region_not_subscriber_location(self):
        result = PhoneLocationAgent().lookup("+1 (479) 395-3500")

        self.assertEqual(result["number"], "+14793953500")
        self.assertEqual(result["country"], "United States")
        self.assertEqual(result["region"], "Arkansas")
        self.assertTrue(result["is_valid"])
        self.assertIn("does not identify the subscriber", result["limitation"])

    def test_invalid_number_is_reported(self):
        with self.assertRaises(ValueError):
            PhoneNumberLocationTool().lookup("not a phone number")


if __name__ == "__main__":
    unittest.main()
