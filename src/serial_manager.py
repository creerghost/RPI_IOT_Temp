import serial


class SerialManager:
    """
    Manages the serial communication with the microcontroller.
    """

    def __init__(self):
        """
        Initializes the SerialManager with no active connection.
        """
        self.connection = None

    def connect(self, port_name, baud_rate):
        """
        Establishes a connection to the specified serial port.
        Raises an Exception if the connection fails.
        """
        try:
            self.connection = serial.Serial(port_name, baud_rate, timeout=1)
        except Exception as e:
            raise Exception(f"Connection failed to {port_name}: {e}")

    def disconnect(self):
        """
        Safely closes the serial connection if it is open.
        """
        if self.connection and self.connection.is_open:
            self.connection.close()

    def read_temperature(self):
        """
        Reads a single line of data from the serial port.
        Decodes the bytes to a string and converts it to a float.
        Returns the temperature as a float, or None if no valid data is ready.
        """
        if self.connection and self.connection.in_waiting:
            try:
                line = self.connection.readline().decode('utf-8').strip()
                if line:
                    return float(line)
            except ValueError:
                pass
        return None
