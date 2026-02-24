"""Mock implementations for embedded C functions."""


class ArduinoConstants:
    """Arduino-like constants for testing."""
    pass


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def constrain(x, a, b):
    """Constrain a value to be within a range."""
    return max(a, min(x, b))


def arduino_constrain(x, a, b):
    """Arduino-style constrain function."""
    return constrain(x, a, b)


class MockUART:
    """Mock UART interface for testing."""
    def __init__(self, port=None, baudrate=9600):
        self.port = port
        self.baudrate = baudrate
        self.buffer = []
        self.enabled = True

    def write(self, data):
        """Write data to the UART buffer."""
        if isinstance(data, str):
            data = data.encode()
        self.buffer.extend(data)
        return len(data)

    def read(self, size=None):
        """Read data from the UART buffer."""
        if not self.buffer:
            return b''
        if size is None or size >= len(self.buffer):
            result = bytes(self.buffer)
            self.buffer = []
            return result
        result = bytes(self.buffer[:size])
        self.buffer = self.buffer[size:]
        return result

    def readinto(self, buf):
        """Read data into a buffer."""
        data = self.read(len(buf))
        for i, byte in enumerate(data):
            buf[i] = byte
        return len(data)

    def readline(self):
        """Read a line from UART."""
        if not self.buffer:
            return b''
        if b'\n' in self.buffer:
            idx = self.buffer.index(b'\n') + 1
            result = bytes(self.buffer[:idx])
            self.buffer = self.buffer[idx:]
            return result
        result = bytes(self.buffer)
        self.buffer = []
        return result

    def any(self):
        """Return number of bytes available for reading."""
        return len(self.buffer)

    def flush(self):
        """Flush the buffer."""
        self.buffer = []
