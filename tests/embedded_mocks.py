"""Mock implementations of Arduino functions for testing."""


class ArduinoConstants:
    """Provides Arduino-like constants for testing."""
    pass


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    if x < a:
        return a
    elif x > b:
        return b
    else:
        return x


class MockUART:
    """Mock UART for testing serial communication."""
    def __init__(self):
        self.buffer = ""
    
    def begin(self, speed):
        """Initialize UART with given speed."""
        pass
    
    def print(self, data):
        """Print data to buffer."""
        self.buffer += str(data)
    
    def println(self, data):
        """Print data with newline to buffer."""
        self.buffer += str(data) + "\n"
    
    def get_buffer(self):
        """Get and clear buffer."""
        result = self.buffer
        self.buffer = ""
        return result

