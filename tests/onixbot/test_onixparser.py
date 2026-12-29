import io
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "onix-bot"))

import onixparser


def onix_feed(*language_codes):
    products = "".join(
        "<Product>"
        + (
            "<Language><LanguageRole>01</LanguageRole>"
            f"<LanguageCode>{code}</LanguageCode></Language>"
            if code
            else ""
        )
        + "</Product>"
        for code in language_codes
    )
    return io.BytesIO(f"<ONIXMessage>{products}</ONIXMessage>".encode())


class OnixLanguageTestCase(unittest.TestCase):
    def test_language_code_uses_code_list_value(self):
        product = onixparser.OnixFeedParser(onix_feed("eng")).products[0]
        self.assertEqual(product.languages, "English")

    def test_language_code_uses_code_list_value_for_other_language(self):
        product = onixparser.OnixFeedParser(onix_feed("fre")).products[0]
        self.assertEqual(product.languages, "French")

    def test_unknown_language_code_is_kept(self):
        product = onixparser.OnixFeedParser(onix_feed("xyz")).products[0]
        self.assertEqual(product.languages, "xyz")

    def test_missing_language_returns_empty_string(self):
        product = onixparser.OnixFeedParser(onix_feed("")).products[0]
        self.assertEqual(product.languages, "")

    def test_each_product_uses_its_own_language(self):
        products = onixparser.OnixFeedParser(onix_feed("eng", "fre", "")).products
        self.assertEqual(
            [product.languages for product in products],
            ["English", "French", ""],
        )

    def test_get_json_uses_code_list_language(self):
        product = onixparser.OnixFeedParser(onix_feed("eng")).products[0]
        self.assertEqual(json.loads(product.get_json)["languages"], "English")


if __name__ == "__main__":
    unittest.main()
