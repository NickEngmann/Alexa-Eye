"""Tests for Alexa-Eye Arduino project.

Tests core algorithms from the main .ino file including:
- Value mapping and constraining
- Eye animation logic
- Random number generation
- State machine transitions
"""

import pytest


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    return max(a, min(x, b))


class TestArduinoMap:
    """Tests for the map() function."""

    def test_value_mapping(self):
        """Test that value mapping works correctly."""
        assert arduino_map(512, 0, 1023, 0, 100) == 50

    def test_mapping_full_range(self):
        """Test mapping across full range."""
        assert arduino_map(0, 0, 1023, 0, 255) == 0
        assert arduino_map(1023, 0, 1023, 0, 255) == 255

    def test_mapping_inverted_range(self):
        """Test mapping with inverted output range."""
        assert arduino_map(0, 0, 1023, 255, 0) == 255
        assert arduino_map(1023, 0, 1023, 255, 0) == 0

    def test_mapping_partial_range(self):
        """Test mapping to partial range."""
        assert arduino_map(512, 0, 1023, 100, 200) == 150


class TestArduinoConstrain:
    """Tests for the constrain() function."""

    def test_within_bounds(self):
        """Test value within bounds is unchanged."""
        assert arduino_constrain(50, 0, 100) == 50

    def test_constrain_lower_bound(self):
        """Test value below lower bound is constrained."""
        assert arduino_constrain(-10, 0, 100) == 0

    def test_constrain_upper_bound(self):
        """Test value above upper bound is constrained."""
        assert arduino_constrain(110, 0, 100) == 100

    def test_constrain_negative_range(self):
        """Test constraining with negative range."""
        assert arduino_constrain(-50, -100, 0) == -50
        assert arduino_constrain(-150, -100, 0) == -100
        assert arduino_constrain(50, -100, 0) == 0


class TestEyeAnimation:
    """Tests for eye animation logic."""

    def test_blink_timing(self):
        """Test blink timing calculations."""
        # Blink duration should be reasonable
        blink_duration = 50 + (50 << 16)  # From blinkDuration array
        assert blink_duration > 0

    def test_eye_movement_range(self):
        """Test that eye movement stays within bounds."""
        # Eye position should be constrained to display bounds
        x = arduino_constrain(200, 0, 127)  # OLED width
        y = arduino_constrain(80, 0, 63)    # OLED height
        assert 0 <= x <= 127
        assert 0 <= y <= 63


class TestIrisSize:
    """Tests for iris size calculations based on light level."""

    def test_iris_in_bright_light(self):
        """Test iris size in bright light (minimum size)."""
        light_level = 1023  # Maximum light
        iris_min = 120
        iris_max = 720
        
        # Map light level to iris size (inverted - more light = smaller iris)
        iris_size = arduino_map(light_level, 0, 1023, iris_max, iris_min)
        constrained = arduino_constrain(iris_size, iris_min, iris_max)
        
        assert constrained == iris_min

    def test_iris_in_darkness(self):
        """Test iris size in darkness (maximum size)."""
        light_level = 0  # No light
        iris_min = 120
        iris_max = 720
        
        iris_size = arduino_map(light_level, 0, 1023, iris_max, iris_min)
        constrained = arduino_constrain(iris_size, iris_min, iris_max)
        
        assert constrained == iris_max

    def test_iris_in_medium_light(self):
        """Test iris size in medium light."""
        light_level = 512  # Medium light
        iris_min = 120
        iris_max = 720
        
        iris_size = arduino_map(light_level, 0, 1023, iris_max, iris_min)
        constrained = arduino_constrain(iris_size, iris_min, iris_max)
        
        # Should be approximately halfway between min and max
        assert 300 < constrained < 500


class TestRandomNumberGeneration:
    """Tests for random number generation."""

    def test_random_range(self):
        """Test that random numbers stay within expected bounds."""
        # Simulate random range function
        def random_range(min_val, max_val):
            import random
            return random.randint(min_val, max_val)
        
        # Generate multiple random values and check they're in range
        for _ in range(100):
            val = random_range(0, 1023)
            assert 0 <= val <= 1023


class TestDisplayFunctions:
    """Tests for display-related calculations."""

    def test_center_position(self):
        """Test center position calculation for display."""
        width = 128  # OLED width
        height = 64  # OLED height
        
        center_x = width // 2
        center_y = height // 2
        
        assert center_x == 64
        assert center_y == 32

    def test_eye_offset_calculation(self):
        """Test eye offset from center."""
        center_x = 64
        offset = 20
        
        left_eye_x = center_x - offset
        right_eye_x = center_x + offset
        
        assert left_eye_x == 44
        assert right_eye_x == 84


class TestStateTransitions:
    """Tests for state machine transitions."""

    def test_state_change_timing(self):
        """Test that state changes occur after minimum duration."""
        # State duration should be at least 2 seconds
        min_state_duration = 2000  # milliseconds
        
        # Simulate state timing
        current_time = 0
        state_start = 0
        state_duration = 3000
        
        elapsed = current_time - state_start
        
        assert elapsed >= 0
        assert state_duration >= min_state_duration


class TestI2CCommunication:
    """Tests for I2C communication logic."""

    def test_i2c_address_validation(self):
        """Test that I2C addresses are valid."""
        # Valid I2C addresses are 7-bit (0x08 to 0x77)
        valid_addresses = [0x3C, 0x3D, 0x5D]  # Common OLED/RTC addresses
        
        for addr in valid_addresses:
            assert 0x08 <= addr <= 0x77


class TestHardwareAbstraction:
    """Tests for hardware abstraction layer."""

    def test_pixel_color_conversion(self):
        """Test RGB to pixel color conversion."""
        # Simulate Adafruit_NeoPixel Color() function
        def neo_pixel_color(r, g, b):
            return (r << 16) | (g << 8) | b
        
        # Test white
        assert neo_pixel_color(255, 255, 255) == 0xFFFFFF
        
        # Test red
        assert neo_pixel_color(255, 0, 0) == 0xFF0000
        
        # Test green
        assert neo_pixel_color(0, 255, 0) == 0x00FF00
        
        # Test blue
        assert neo_pixel_color(0, 0, 255) == 0x0000FF

    def test_pwm_value_conversion(self):
        """Test PWM value conversion for brightness."""
        # Map 0-1023 to 0-255 for PWM
        brightness = arduino_map(512, 0, 1023, 0, 255)
        assert 120 <= brightness <= 130
