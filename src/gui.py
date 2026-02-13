import tkinter as tk
from tkinter import messagebox

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


class ApplicationGUI:
    """
    Constructs the Graphical User Interface using Tkinter.
    """

    def __init__(self, root, start_cb, stop_cb):
        """
        Initializes the main window and stores callback references.
        """
        self.root = root
        self.root.title("IoT Monitor Project")
        self.root.geometry("600x750")

        self.start_cmd = start_cb
        self.stop_cmd = stop_cb

        self._build_interface()

    def _build_interface(self):
        """
        Assembles the visual elements.
        Layout consists of a top control frame and a bottom graph area.
        """
        top_frame = tk.Frame(self.root, pady=15)
        top_frame.pack(side=tk.TOP, fill=tk.X)

        self.btn_action = tk.Button(
            top_frame,
            text="START",
            command=self.toggle_button,
            bg="#d9ffcc",
            width=20,
            height=2
        )
        self.btn_action.pack()

        self.lbl_temp = tk.Label(
            self.root,
            text="--.-°C",
            font=("Arial", 60, "bold"),
            fg="#333"
        )
        self.lbl_temp.pack(pady=10)

        graph_frame = tk.Frame(self.root)
        graph_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.fig = Figure(figsize=(5, 4), dpi=100)
        self.ax = self.fig.add_subplot(111)

        self.ax.set_title("Live Temperature")
        self.ax.set_ylabel("Temperature (°C)")
        self.ax.set_xlabel("Time (Seconds)")
        self.ax.grid(True)

        self.line_plot, = self.ax.plot([], [], 'b-', linewidth=2)

        self.canvas = FigureCanvasTkAgg(self.fig, master=graph_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def toggle_button(self):
        """
        Switches between calling the start or stop command based on current state.
        """
        if self.btn_action['text'] == "START":
            self.start_cmd()
        else:
            self.stop_cmd()

    def set_running(self, is_running):
        """
        Updates the button appearance and status text to reflect
        recording state.
        """
        if is_running:
            self.btn_action.config(text="STOP", bg="#ffcccc")
        else:
            self.btn_action.config(text="START", bg="#d9ffcc")

    def update_labels(self, temp, is_alarm):
        """
        Updates the numerical temperature display.
        Changes text color to red if the alarm flag is True.
        """
        self.lbl_temp.config(text=f"{temp:.1f}°C")

        if is_alarm:
            self.lbl_temp.config(fg="red")
        else:
            self.lbl_temp.config(fg="green")

    def show_msg(self, title, msg, is_error=False):
        """
         displays a popup message box.
        """
        if is_error:
            messagebox.showerror(title, msg)
        else:
            messagebox.showinfo(title, msg)

    def run(self):
        self.root.mainloop()

