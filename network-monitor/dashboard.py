import customtkinter as ctk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from collections import deque
from data import history

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class NetworkDashboard(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("SMART NETWORK MONITOR PRO")
        self.geometry("1200x700")
        self.configure(fg_color="#0B1120")

        # HEADER
        header = ctk.CTkFrame(self, height=70)
        header.pack(fill="x", padx=10, pady=10)

        title = ctk.CTkLabel(
            header,
            text="🌐 SMART NETWORK MONITOR PRO",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=15)

        # STATUS CARDS
        card_frame = ctk.CTkFrame(self)
        card_frame.pack(fill="x", padx=20)

        self.online_label = ctk.CTkLabel(
            card_frame,
            text="Online: 0",
            font=("Arial", 18, "bold"),
            text_color="green"
        )
        self.online_label.pack(side="left", padx=30, pady=10)

        self.offline_label = ctk.CTkLabel(
            card_frame,
            text="Offline: 0",
            font=("Arial", 18, "bold"),
            text_color="red"
        )
        self.offline_label.pack(side="left", padx=30)

        # DEVICE AREA
        self.device_frame = ctk.CTkScrollableFrame(
            self,
            width=500,
            height=250
        )
        self.device_frame.pack(fill="x", padx=20, pady=10)

        self.labels = {}

        # GRAPH
        self.fig = Figure(figsize=(8, 3), dpi=100)

        self.ax = self.fig.add_subplot(111)

        self.ax.set_title(
            "Network Latency Trend",
            color="white"
        )

        self.fig.patch.set_facecolor("#1E293B")
        self.ax.set_facecolor("#1E293B")

        self.canvas = FigureCanvasTkAgg(
            self.fig,
            self
        )

        self.canvas.get_tk_widget().pack(
            fill="both",
            padx=20,
            pady=10
        )

        # ALERT BOX
        self.alert_box = ctk.CTkTextbox(
            self,
            height=120,
            font=("Consolas", 12)
        )

        self.alert_box.pack(
            fill="both",
            padx=20,
            pady=10
        )

    def update_device(self, name, status, latency):

        if name not in self.labels:

            card = ctk.CTkLabel(
                self.device_frame,
                text="",
                font=("Arial", 14),
                anchor="w"
            )

            card.pack(fill="x", pady=5)

            self.labels[name] = card

        text = (
            f"📡 {name}"
            f"   |   {status}"
            f"   |   {latency if latency else '-'} ms"
        )

        if status == "ONLINE":
            color = "#22C55E"
        else:
            color = "#EF4444"

        self.labels[name].configure(
            text=text,
            text_color=color
        )

        if latency:
            history[name].append(latency)
        else:
            history[name].append(0)

        self.update_counts()

        self.update_graph(name)

    def update_counts(self):

        online = 0
        offline = 0

        for label in self.labels.values():

            text = label.cget("text")

            if "ONLINE" in text:
                online += 1
            else:
                offline += 1

        self.online_label.configure(
            text=f"Online: {online}"
        )

        self.offline_label.configure(
            text=f"Offline: {offline}"
        )

    def update_graph(self, device):

        self.ax.clear()

        self.ax.set_title(
            f"{device} Latency Trend",
            color="white"
        )

        self.ax.set_xlabel("Time")
        self.ax.set_ylabel("Latency (ms)")

        self.ax.plot(
            list(history[device]),
            marker="o",
            linewidth=2
        )

        self.canvas.draw()

    def add_alert(self, msg):

        self.alert_box.insert(
            "end",
            "⚠ " + msg + "\n"
        )

        self.alert_box.see("end")