"""Unit tests for the Mood Meter application."""

import os
import unittest
from utils import validate_mood, validate_intensity, recursive_total_intensity
from mood_manager import log_mood, fetch_all_moods, generate_analytics

TEST_CSV = "test_moods.csv"


class TestMoodMeter(unittest.TestCase):
    """Test cases for validation, recursion, and file storage."""

    def tearDown(self):
        """Remove temporary test CSV file after each test."""
        if os.path.exists(TEST_CSV):
            os.remove(TEST_CSV)

    def test_valid_mood(self):
        """Test valid mood string formatting."""
        self.assertEqual(validate_mood("  happy "), "Happy")

    def test_invalid_mood(self):
        """Test that unsupported moods raise ValueError."""
        with self.assertRaises(ValueError):
            validate_mood("Bored")

    def test_valid_intensity(self):
        """Test valid integer range for intensity."""
        self.assertEqual(validate_intensity("8"), 8)

    def test_invalid_intensity(self):
        """Test out-of-range intensity raises ValueError."""
        with self.assertRaises(ValueError):
            validate_intensity("15")

    def test_recursive_sum(self):
        """Test recursive intensity summation."""
        self.assertEqual(recursive_total_intensity([4, 6, 10]), 20)

    def test_log_and_analytics(self):
        """Test CSV logging and analytics calculation."""
        log_mood("Calm", 7, "Morning walk", filename=TEST_CSV)
        log_mood("Happy", 9, "Finished project", filename=TEST_CSV)

        records = fetch_all_moods(filename=TEST_CSV)
        self.assertEqual(len(records), 2)

        stats = generate_analytics(filename=TEST_CSV)
        self.assertEqual(stats["average_intensity"], 8.0)
        self.assertEqual(stats["mood_counts"]["Calm"], 1)


if __name__ == "__main__":
    unittest.main()