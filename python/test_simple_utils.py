import unittest

from python.Simple_utils import (
    celsius_to_fahrenheit,
    count_words,
    reverse_string,
)


class ReverseStringTests(unittest.TestCase):
    def test_reverses_characters(self):
        for text, expected in (
            ("abcde", "edcba"),
            ("ab cd!", "!dc ba"),
            ("café🙂", "🙂éfac"),
        ):
            with self.subTest(text=text):
                self.assertEqual(reverse_string(text), expected)

    def test_leaves_empty_and_single_character_strings_unchanged(self):
        self.assertEqual(reverse_string(""), "")
        self.assertEqual(reverse_string("x"), "x")


class CountWordsTests(unittest.TestCase):
    def test_counts_words_separated_by_mixed_whitespace(self):
        self.assertEqual(count_words(" \talpha  beta\ngamma\u00a0delta\r\n"), 4)

    def test_keeps_punctuation_inside_whitespace_delimited_words(self):
        self.assertEqual(count_words("one,two don't stop."), 3)

    def test_returns_zero_for_empty_or_whitespace_only_input(self):
        self.assertEqual(count_words(""), 0)
        self.assertEqual(count_words(" \t\r\n\u00a0"), 0)


class CelsiusToFahrenheitTests(unittest.TestCase):
    def test_converts_reference_temperatures(self):
        for celsius, expected in ((0, 32), (100, 212), (-40, -40)):
            with self.subTest(celsius=celsius):
                self.assertEqual(celsius_to_fahrenheit(celsius), expected)

    def test_preserves_fractional_results(self):
        for celsius, expected in ((36.6, 97.88), (-10.5, 13.1)):
            with self.subTest(celsius=celsius):
                self.assertAlmostEqual(celsius_to_fahrenheit(celsius), expected)
