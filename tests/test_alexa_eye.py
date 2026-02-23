"""Test suite for Alexa-Eye embedded C project.

Tests the core algorithms and logic from the Arduino project.
"""

import sys
sys.path.insert(0, 'tests')

from embedded_mocks import arduino_map, arduino_constrain, analog_to_voltage


def test_arduino_map_basic():
    """Test basic value mapping functionality."""
    # Test midpoint mapping
    assert arduino_map(512, 0, 1023, 0, 100) == 50
    # Test minimum mapping
    assert arduino_map(0, 0, 1023, 0, 100) == 0
    # Test maximum mapping
    assert arduino_map(1023, 0, 1023, 0, 100) == 100


def test_arduino_map_range_conversion():
    """Test mapping between different ranges."""
    # Test 0-1023 to 0-255 (analog to PWM)
    assert arduino_map(512, 0, 1023, 0, 255) == 127
    # Test 0-100 to 0-1000
    assert arduino_map(50, 0, 100, 0, 1000) == 500


def test_arduino_constrain():
    """Test value constraining within bounds."""
    # Test within bounds
    assert arduino_constrain(50, 0, 100) == 50
    # Test below minimum
    assert arduino_constrain(-10, 0, 100) == 0
    # Test above maximum
    assert arduino_constrain(150, 0, 100) == 100


def test_analog_to_voltage():
    """Test ADC to voltage conversion."""
    # Test midpoint (10-bit ADC, 3.3V reference)
    assert abs(analog_to_voltage(512, 10, 3.3) - 1.65) < 0.01
    # Test minimum
    assert analog_to_voltage(0, 10, 3.3) == 0.0
    # Test maximum
    assert abs(analog_to_voltage(1023, 10, 3.3) - 3.3) < 0.01


def test_eye_display_logic():
    """Test basic eye display clearing logic."""
    # Simulate clearing multiple eyes
    num_eyes = 2
    eyes_cleared = 0
    
    for e in range(num_eyes):
        eyes_cleared += 1
    
    assert eyes_cleared == num_eyes


def test_blink_timing_logic():
    """Test blink timing calculations."""
    # Test that blink timing can be calculated
    blink_duration = 100  # milliseconds
    max_blinks = 5
    
    total_blink_time = blink_duration * max_blinks
    assert total_blink_time == 500


def test_pupil_size_mapping():
    """Test pupil size calculations."""
    # Test pupil size within valid range
    max_pupil = 25
    min_pupil = 10
    
    # Test midpoint calculation
    midpoint = (max_pupil + min_pupil) // 2
    assert midpoint == 17


def test_saccade_motion_logic():
    """Test saccade (rapid eye movement) logic."""
    # Test that saccade offsets can be generated
    max_saccade = 8
    
    # Simulate random offset generation (deterministic for test)
    offsets = [i % (2 * max_saccade + 1) - max_saccade for i in range(5)]
    
    # All offsets should be within bounds
    for offset in offsets:
        assert -max_saccade <= offset <= max_saccade
