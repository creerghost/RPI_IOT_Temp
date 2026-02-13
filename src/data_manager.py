import time
from collections import deque

import pandas as pd


class DataManager:
    """
    Handles data storage, history tracking, and Excel export.
    """

    def __init__(self, max_points):
        """
        Initializes the data structures.
        graph_data: Stores temperature values for the graph.
        time_data: Stores relative time values (seconds) for the graph.
        full_log: Stores the complete history for Excel export.
        start_time: Tracks when the recording started to calculate relative time.
        """
        self.graph_data = []
        self.time_data = []
        self.full_log = []
        self.start_time = None

    def reset(self):
        """
        Resets the timer and clears old data for a new recording session.
        Sets start_time to the current time.
        """
        self.start_time = time.time()
        self.full_log = []
        self.graph_data.clear()
        self.time_data.clear()

    def add_reading(self, temperature):
        """
        Adds a new temperature reading.
        Calculates the elapsed time in seconds since reset() was called.
        Appends data to both the visual graph buffers and the permanent log.
        """
        if self.start_time is None:
            self.start_time = time.time()

        elapsed = round(time.time() - self.start_time, 2)

        self.graph_data.append(temperature)
        self.time_data.append(elapsed)

        self.full_log.append({
            "Time (s)": elapsed,
            "Temperature": temperature
        })

    def export_to_excel(self):
        """
        Converts the full log into a pandas DataFrame and saves it as an Excel file.
        Returns the filename if successful, or None if there is no data.
        """
        if not self.full_log:
            return None

        filename = f"Run_{int(time.time())}.xlsx"

        df = pd.DataFrame(self.full_log)
        df.to_excel(filename, index=False)

        return filename
