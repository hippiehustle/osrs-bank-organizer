"""Anti-ban system for human-like behavior simulation"""

import random
import time
import numpy as np
from typing import Tuple, Optional
from ..utils.logger import Logger


class AntiBanSystem:
    """Implements human-like behavior patterns and safety measures"""

    def __init__(self, config: dict):
        """
        Initialize anti-ban system

        Args:
            config: Safety configuration from config.yaml
        """
        self.config = config
        self.logger = Logger("AntiBan")
        self.action_count = 0
        self.session_start = time.time()
        self.last_action_time = time.time()
        self.max_actions_per_second = config.get('max_operations_per_second', 10)

        # Behavior patterns
        self.fatigue_factor = 1.0  # Increases over time to slow actions
        self.break_intervals = []
        self.last_break = time.time()

    def human_delay(self, min_ms: int = 50, max_ms: int = 200) -> float:
        """
        Generate human-like delay with normal distribution

        Args:
            min_ms: Minimum delay in milliseconds
            max_ms: Maximum delay in milliseconds

        Returns:
            Delay time in seconds
        """
        # Use normal distribution centered between min and max
        mean = (min_ms + max_ms) / 2
        std_dev = (max_ms - min_ms) / 6  # 99.7% within range

        delay_ms = np.random.normal(mean, std_dev)
        delay_ms = max(min_ms, min(max_ms, delay_ms))

        # Apply fatigue factor (slower over time)
        delay_ms *= self.fatigue_factor

        return delay_ms / 1000.0

    def mouse_movement_delay(self, distance: float) -> float:
        """
        Calculate realistic mouse movement time based on Fitts's Law

        Args:
            distance: Pixel distance to move

        Returns:
            Movement time in seconds
        """
        # Fitts's Law: T = a + b * log2(D/W + 1)
        # where T is time, D is distance, W is target width
        # Simplified for general movement

        a = 0.05  # Base time (50ms)
        b = 0.1   # Scaling factor

        # Assume target width of 20 pixels
        target_width = 20

        if distance <= 0:
            return a

        time_s = a + b * np.log2(distance / target_width + 1)

        # Add some randomness
        time_s *= random.uniform(0.8, 1.2)

        return time_s

    def random_mouse_offset(self, max_offset: int = 5) -> Tuple[int, int]:
        """
        Generate random mouse position offset for more natural clicks

        Args:
            max_offset: Maximum pixel offset from center

        Returns:
            (x_offset, y_offset) tuple
        """
        x = random.randint(-max_offset, max_offset)
        y = random.randint(-max_offset, max_offset)
        return (x, y)

    def should_take_break(self) -> bool:
        """
        Determine if bot should take a break

        Returns:
            True if break is needed, False otherwise
        """
        session_duration = time.time() - self.session_start
        time_since_last_break = time.time() - self.last_break

        # Take a break every 10-20 minutes
        break_interval = random.uniform(600, 1200)

        if time_since_last_break > break_interval:
            return True

        # Random chance to take short break (1% per minute)
        if random.random() < (session_duration / 6000):
            return True

        return False

    def take_break(self):
        """Execute a break period with random duration"""
        # Short break: 2-10 seconds
        # Long break: 30-120 seconds
        if random.random() < 0.8:
            duration = random.uniform(2, 10)
            self.logger.info(f"Taking short break ({duration:.1f}s)")
        else:
            duration = random.uniform(30, 120)
            self.logger.info(f"Taking long break ({duration:.1f}s)")

        time.sleep(duration)
        self.last_break = time.time()

        # Reset fatigue slightly after break
        self.fatigue_factor = max(1.0, self.fatigue_factor * 0.8)

    def random_action(self):
        """Perform random human-like actions (mouse movements, pauses)"""
        actions = [
            self._random_mouse_movement,
            self._random_pause,
            self._random_inventory_check
        ]

        action = random.choice(actions)
        action()

    def _random_mouse_movement(self):
        """Simulate random mouse movement"""
        self.logger.debug("Random mouse movement")
        time.sleep(self.human_delay(100, 500))

    def _random_pause(self):
        """Random pause as if reading or thinking"""
        duration = random.uniform(0.5, 2.0)
        self.logger.debug(f"Random pause ({duration:.1f}s)")
        time.sleep(duration)

    def _random_inventory_check(self):
        """Simulate checking inventory or stats"""
        self.logger.debug("Random inventory check")
        time.sleep(self.human_delay(200, 800))

    def rate_limit_check(self) -> bool:
        """
        Check if action should be throttled

        Returns:
            True if action can proceed, False if rate limited
        """
        current_time = time.time()
        time_since_last_action = current_time - self.last_action_time

        # Enforce minimum time between actions
        min_time_between_actions = 1.0 / self.max_actions_per_second

        if time_since_last_action < min_time_between_actions:
            wait_time = min_time_between_actions - time_since_last_action
            self.logger.warning(f"Rate limited, waiting {wait_time:.3f}s")
            time.sleep(wait_time)

        self.last_action_time = time.time()
        self.action_count += 1

        # Increase fatigue over time
        self.fatigue_factor = min(2.0, 1.0 + (self.action_count * 0.001))

        return True

    def randomize_click_pattern(self) -> str:
        """
        Choose random click pattern

        Returns:
            Click pattern type: 'single', 'double', 'hold'
        """
        patterns = {
            'single': 0.85,   # 85% single clicks
            'double': 0.10,   # 10% double clicks (for accidents)
            'hold': 0.05      # 5% hold clicks
        }

        rand = random.random()
        cumulative = 0

        for pattern, probability in patterns.items():
            cumulative += probability
            if rand <= cumulative:
                return pattern

        return 'single'

    def misclick_chance(self) -> bool:
        """
        Determine if a misclick should occur

        Returns:
            True if should simulate misclick, False otherwise
        """
        # 2% chance of misclick
        return random.random() < 0.02

    def reaction_time(self, base_ms: int = 200) -> float:
        """
        Generate human reaction time delay

        Args:
            base_ms: Base reaction time in milliseconds

        Returns:
            Reaction time in seconds
        """
        # Human reaction time follows log-normal distribution
        # Mean around 200-300ms, can go up to 500-700ms
        mu = np.log(base_ms)
        sigma = 0.3

        reaction_ms = np.random.lognormal(mu, sigma)
        reaction_ms = max(150, min(700, reaction_ms))

        return reaction_ms / 1000.0

    def typing_delay(self, text_length: int) -> float:
        """
        Calculate typing delay based on text length

        Args:
            text_length: Number of characters to type

        Returns:
            Total typing time in seconds
        """
        # Average typing speed: 40-60 WPM (words per minute)
        # Average word length: 5 characters
        # Convert to characters per second

        wpm = random.uniform(40, 60)
        chars_per_second = (wpm * 5) / 60

        base_time = text_length / chars_per_second

        # Add randomness for mistakes, corrections
        variation = random.uniform(0.8, 1.4)

        return base_time * variation

    def get_random_pause_reason(self) -> str:
        """
        Get random pause reason for logging

        Returns:
            Reason string
        """
        reasons = [
            "Reading chat",
            "Checking stats",
            "Looking at inventory",
            "Distracted moment",
            "Planning next action",
            "Adjusting camera"
        ]
        return random.choice(reasons)

    def should_perform_random_action(self) -> bool:
        """
        Determine if should perform random action

        Returns:
            True if should perform random action, False otherwise
        """
        # 5% chance every 30 seconds
        time_factor = (time.time() - self.session_start) % 30
        if time_factor < 0.1:  # Small window
            return random.random() < 0.05
        return False

    def get_session_stats(self) -> dict:
        """
        Get current session statistics

        Returns:
            Dictionary of session stats
        """
        session_duration = time.time() - self.session_start

        return {
            'session_duration': session_duration,
            'total_actions': self.action_count,
            'actions_per_minute': (self.action_count / session_duration) * 60 if session_duration > 0 else 0,
            'fatigue_factor': self.fatigue_factor,
            'time_since_last_break': time.time() - self.last_break
        }

    def reset_session(self):
        """Reset session counters"""
        self.logger.info("Resetting session statistics")
        self.action_count = 0
        self.session_start = time.time()
        self.last_break = time.time()
        self.fatigue_factor = 1.0
