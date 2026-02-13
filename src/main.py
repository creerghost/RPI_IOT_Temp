import threading
import time
import tkinter as tk

import matplotlib.animation as animation

import config
from data_manager import DataManager
from email_alerter import EmailAlerter
from gui import ApplicationGUI
from serial_manager import SerialManager


class MainApp:
    """
    Main Application Controller.
    Coordinates interaction between Serial, Data, Email, and GUI modules.
    """

    def __init__(self):
        """
        Initializes all subsystems and starts the GUI animation loop.
        """
        self.root = tk.Tk()

        self.serial = SerialManager()
        self.data = DataManager(max_points=config.GRAPH_POINTS)
        self.email = EmailAlerter()

        self.is_running = False

        self.gui = ApplicationGUI(
            self.root,
            start_cb=self.start,
            stop_cb=self.stop
        )

        self.ani = animation.FuncAnimation(
            self.gui.fig,
            self.update_graph,
            interval=100,
            cache_frame_data=False
        )

    def run(self):
        self.gui.run()

    def start(self):
        """
        Initiates the recording process.
        Connects to the serial port, resets data history, and starts the
        background reading thread.
        """
        port = config.SERIAL_PORT
        try:
            self.serial.connect(port, config.BAUD_RATE)

            self.data.reset()

            self.is_running = True
            self.gui.set_running(True)
            threading.Thread(target=self.read_loop, daemon=True).start()
        except Exception as e:
            self.gui.show_msg("Error", str(e), is_error=True)

    def stop(self):
        """
        Stops the recording process.
        Disconnects the serial port and automatically saves the data to Excel.
        """
        self.is_running = False
        self.serial.disconnect()
        self.gui.set_running(False)

        try:
            filename = self.data.export_to_excel()
            if filename:
                self.gui.show_msg("Auto-Save", f"Data saved to:\n{filename}")
            else:
                self.gui.show_msg("Info", "No data to save.")
        except Exception as e:
            self.gui.show_msg("Save Error", str(e), is_error=True)

    def read_loop(self):
        """
        The main background loop.
        Reads data from the sensor, updates the data manager, checks for alarms,
        sends emails if necessary, and schedules GUI updates.
        """
        while self.is_running:
            temp = self.serial.read_temperature()

            if temp is not None:
                self.data.add_reading(temp)

                is_alarm = False
                if config.ALARM_MODE == 'OVERHEAT':
                    if temp >= config.ALARM_THRESHOLD:
                        is_alarm = True
                elif config.ALARM_MODE == 'FREEZE':
                    if temp <= config.ALARM_THRESHOLD:
                        is_alarm = True

                if is_alarm:
                    self.email.check_and_send(temp)

                self.gui.root.after(
                    0,
                    lambda: self.gui.update_labels(temp, is_alarm)
                )

            time.sleep(0.05)

    def update_graph(self, i):
        """
        Updates the matplotlib graph.
        Plots Temperature (Y) against Relative Time (X).
        Automatically scales the axes to fit the data.
        """
        if self.is_running:
            y_data = self.data.graph_data
            x_data = self.data.time_data

            if not x_data:
                return self.gui.line_plot,
            self.gui.line_plot.set_data(x_data, y_data)

            current_max_x = max(x_data)
            self.gui.ax.set_xlim(0, max(current_max_x, 10)) 
            self.gui.ax.set_ylim(min(y_data) - 2, max(y_data) + 2)
        return self.gui.line_plot,


if __name__ == "__main__":
    app = MainApp()
    app.run()
