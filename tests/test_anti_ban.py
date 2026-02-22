"""Tests for anti-ban system"""

import unittest
import time
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from memory.anti_ban import AntiBanSystem


class TestAntiBanSystem(unittest.TestCase):
    """Tests for AntiBanSystem class"""

    def setUp(self):
        """Set up test fixtures"""
        self.config = {
            'max_operations_per_second': 10
        }
        self.anti_ban = AntiBanSystem(self.config)

    def test_human_delay(self):
        """Test human-like delay generation"""
        delay = self.anti_ban.human_delay(50, 200)

        self.assertGreaterEqual(delay, 0.05)
        self.assertLessEqual(delay, 0.25)  # Allow some margin

    def test_mouse_movement_delay(self):
        """Test mouse movement delay calculation"""
        # Short distance
        delay1 = self.anti_ban.mouse_movement_delay(50)

        # Long distance
        delay2 = self.anti_ban.mouse_movement_delay(500)

        # Longer distance should take more time
        self.assertGreater(delay2, delay1)

    def test_random_mouse_offset(self):
        """Test random mouse offset"""
        x, y = self.anti_ban.random_mouse_offset(5)

        self.assertGreaterEqual(x, -5)
        self.assertLessEqual(x, 5)
        self.assertGreaterEqual(y, -5)
        self.assertLessEqual(y, 5)

    def test_reaction_time(self):
        """Test reaction time generation"""
        reaction = self.anti_ban.reaction_time(200)

        # Reaction time should be reasonable (150ms - 700ms)
        self.assertGreaterEqual(reaction, 0.15)
        self.assertLessEqual(reaction, 0.7)

    def test_typing_delay(self):
        """Test typing delay calculation"""
        # Short text
        delay1 = self.anti_ban.typing_delay(5)

        # Long text
        delay2 = self.anti_ban.typing_delay(50)

        # Longer text should take more time
        self.assertGreater(delay2, delay1)

    def test_rate_limiting(self):
        """Test rate limiting"""
        # Set max 10 ops per second
        start_time = time.time()

        # Try to do 5 operations
        for i in range(5):
            self.anti_ban.rate_limit_check()

        elapsed = time.time() - start_time

        # Should take at least 0.4 seconds (5 ops * 0.1s per op minimum)
        # Allow some margin for processing time
        self.assertGreater(elapsed, 0.3)

    def test_click_pattern(self):
        """Test click pattern randomization"""
        pattern = self.anti_ban.randomize_click_pattern()

        self.assertIn(pattern, ['single', 'double', 'hold'])

    def test_misclick_chance(self):
        """Test misclick probability"""
        # Test multiple times
        misclicks = sum(1 for _ in range(1000) if self.anti_ban.misclick_chance())

        # Should be around 2% (20 out of 1000)
        # Allow reasonable margin
        self.assertGreater(misclicks, 5)
        self.assertLess(misclicks, 50)

    def test_session_stats(self):
        """Test session statistics"""
        # Perform some actions
        for _ in range(5):
            self.anti_ban.rate_limit_check()

        stats = self.anti_ban.get_session_stats()

        self.assertGreater(stats['total_actions'], 0)
        self.assertGreaterEqual(stats['session_duration'], 0)
        self.assertGreaterEqual(stats['fatigue_factor'], 1.0)

    def test_reset_session(self):
        """Test session reset"""
        # Perform actions
        for _ in range(5):
            self.anti_ban.rate_limit_check()

        # Reset
        self.anti_ban.reset_session()

        stats = self.anti_ban.get_session_stats()

        self.assertEqual(stats['total_actions'], 0)
        self.assertEqual(stats['fatigue_factor'], 1.0)


if __name__ == "__main__":
    unittest.main()
