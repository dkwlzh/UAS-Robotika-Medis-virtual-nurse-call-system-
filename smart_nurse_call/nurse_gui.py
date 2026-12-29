

import tkinter as tk
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from datetime import datetime


class NurseGUI(Node):

    def __init__(self):
        super().__init__('nurse_gui')

        self.publisher_ = self.create_publisher(
            String, '/nurse_call/status', 10
        )

        self.subscription = self.create_subscription(
            String,
            '/nurse_call/status',
            self.listener_callback,
            10
        )

        self.call_count = 0
        self.last_call_time = "-"

        self.window = tk.Tk()
        self.selected_room = tk.StringVar(value="Kamar 01") 
        self.window.title("Smart Nurse Call - Nurse Station")
        self.window.geometry("950x700")
        self.window.minsize(850, 650)
        self.window.configure(bg="#F1F5F9")

        self.create_gui()
        self.update_clock()
        self.window.after(100, self.spin_ros)

    def create_gui(self):

        header = tk.Frame(self.window, bg="#17365D", height=100)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="SMART NURSE CALL SYSTEM",
            font=("Arial", 22, "bold"),
            fg="white",
            bg="#17365D"
        ).pack(pady=(18, 3))

        tk.Label(
            header,
            text="NURSE STATION DASHBOARD",
            font=("Arial", 11),
            fg="#DCE6F1",
            bg="#17365D"
        ).pack()
        # PILIH KAMAR PASIEN
        room_frame = tk.Frame(self.window, bg="white")
        room_frame.pack(fill="x", padx=25, pady=8)

        tk.Label(
            room_frame,
            text="PILIH KAMAR PASIEN",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#17365D"
        ).pack(side="left", padx=15, pady=12)

        room_menu = tk.OptionMenu(
            room_frame,
            self.selected_room,
            "Kamar 01",
            "Kamar 02",
            "Kamar 03"
        )
        room_menu.config(
            font=("Arial", 11),
            bg="#EAF2F8",
            fg="#17365D",
            width=15
        )
        room_menu.pack(side="left", padx=10)
        clock_frame = tk.Frame(self.window, bg="#F1F5F9")
        clock_frame.pack(fill="x", padx=25, pady=12)

        self.clock_label = tk.Label(
            clock_frame,
            text="00:00:00",
            font=("Arial", 19, "bold"),
            fg="#17365D",
            bg="#F1F5F9"
        )
        self.clock_label.pack(side="right")

        tk.Label(
            clock_frame,
            text="WAKTU SISTEM",
            font=("Arial", 10, "bold"),
            fg="#64748B",
            bg="#F1F5F9"
        ).pack(side="right", padx=12)

        cards = tk.Frame(self.window, bg="#F1F5F9")
        cards.pack(fill="x", padx=25, pady=5)

        status_card = tk.Frame(
            cards, bg="white",
            highlightbackground="#CBD5E1",
            highlightthickness=1
        )
        status_card.pack(
            side="left", fill="both", expand=True, padx=(0, 8)
        )

        tk.Label(
            status_card,
            text="STATUS PASIEN",
            font=("Arial", 11, "bold"),
            fg="#64748B",
            bg="white"
        ).pack(pady=(15, 8))

        self.status_indicator = tk.Label(
            status_card,
            text="●",
            font=("Arial", 30),
            fg="#16A34A",
            bg="white"
        )
        self.status_indicator.pack()

        self.status_label = tk.Label(
            status_card,
            text="TIDAK ADA PANGGILAN",
            font=("Arial", 12, "bold"),
            fg="#16A34A",
            bg="white"
        )
        self.status_label.pack(pady=(3, 18))

        count_card = tk.Frame(
            cards, bg="white",
            highlightbackground="#CBD5E1",
            highlightthickness=1
        )
        count_card.pack(
            side="left", fill="both", expand=True, padx=8
        )

        tk.Label(
            count_card,
            text="TOTAL PANGGILAN",
            font=("Arial", 11, "bold"),
            fg="#64748B",
            bg="white"
        ).pack(pady=(18, 8))

        self.count_label = tk.Label(
            count_card,
            text="0",
            font=("Arial", 30, "bold"),
            fg="#17365D",
            bg="white"
        )
        self.count_label.pack(pady=(0, 18))

        time_card = tk.Frame(
            cards, bg="white",
            highlightbackground="#CBD5E1",
            highlightthickness=1
        )
        time_card.pack(
            side="left", fill="both", expand=True, padx=(8, 0)
        )

        tk.Label(
            time_card,
            text="PANGGILAN TERAKHIR",
            font=("Arial", 11, "bold"),
            fg="#64748B",
            bg="white"
        ).pack(pady=(18, 8))

        self.last_call_label = tk.Label(
            time_card,
            text="-",
            font=("Arial", 20, "bold"),
            fg="#17365D",
            bg="white"
        )
        self.last_call_label.pack(pady=(0, 18))

        control_frame = tk.Frame(
            self.window, bg="white",
            highlightbackground="#CBD5E1",
            highlightthickness=1
        )
        control_frame.pack(fill="x", padx=25, pady=15)

        tk.Label(
            control_frame,
            text="SIMULASI PANGGILAN PASIEN",
            font=("Arial", 14, "bold"),
            fg="#17365D",
            bg="white"
        ).pack(pady=(15, 10))

        button_frame = tk.Frame(control_frame, bg="white")
        button_frame.pack(pady=(5, 18))

        tk.Button(
            button_frame,
            text="CALL",
            font=("Arial", 14, "bold"),
            bg="#DC2626",
            fg="white",
            width=18,
            height=2,
            relief="flat",
            cursor="hand2",
            command=lambda: self.send_status("CALL")
        ).pack(side="left", padx=12)

        tk.Button(
            button_frame,
            text="CANCEL",
            font=("Arial", 14, "bold"),
            bg="#64748B",
            fg="white",
            width=18,
            height=2,
            relief="flat",
            cursor="hand2",
            command=lambda: self.send_status("CANCEL")
        ).pack(side="left", padx=12)

        history_frame = tk.Frame(
            self.window, bg="white",
            highlightbackground="#CBD5E1",
            highlightthickness=1
        )
        history_frame.pack(
            fill="both", expand=True, padx=25, pady=(0, 15)
        )

        tk.Label(
            history_frame,
            text="RIWAYAT NOTIFIKASI",
            font=("Arial", 14, "bold"),
            fg="#17365D",
            bg="white"
        ).pack(anchor="w", padx=15, pady=12)

        text_frame = tk.Frame(history_frame, bg="white")
        text_frame.pack(
            fill="both", expand=True, padx=15, pady=(0, 15)
        )

        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side="right", fill="y")

        self.notification = tk.Text(
            text_frame,
            font=("Consolas", 10),
            bg="#F8FAFC",
            fg="#334155",
            state="disabled",
            wrap="word",
            yscrollcommand=scrollbar.set,
            relief="flat",
            padx=10,
            pady=10
        )
        self.notification.pack(
            side="left", fill="both", expand=True
        )

        scrollbar.config(command=self.notification.yview)

        self.add_notification(
            "Sistem Nurse Station berhasil dijalankan."
        )

        tk.Label(
            self.window,
            text="SMART NURSE CALL SYSTEM | ROS 2 FOXY",
            font=("Arial", 9),
            fg="#64748B",
            bg="#F1F5F9"
        ).pack(pady=(0, 10))

    def send_status(self, status):

        room = self.selected_room.get()
        self.event_room = room

        msg = String()
        msg.data = status
        self.publisher_.publish(msg)

        self.get_logger().info(
            f"Mengirim status: {status} - {room}"
        )
    def listener_callback(self, msg):

        if msg.data == "CALL":
            self.window.after(0, self.update_call)

        elif msg.data == "CANCEL":
            self.window.after(0, self.update_cancel)

    def update_call(self):

        self.call_count += 1
        time_now = datetime.now().strftime("%H:%M:%S")
        self.last_call_time = time_now

        room = getattr(self, "event_room", self.selected_room.get())

        self.status_indicator.config(fg="#DC2626")
        self.status_label.config(
            text=f"{room} MEMBUTUHKAN BANTUAN",
            fg="#DC2626"
        )

        self.count_label.config(text=str(self.call_count))
        self.last_call_label.config(text=time_now)

        self.add_notification(
            f"CALL - {room} membutuhkan bantuan perawat!"
        )

    def update_cancel(self):

        room = getattr(self, "event_room", self.selected_room.get())

        self.status_indicator.config(fg="#16A34A")
        self.status_label.config(
            text=f"{room} - PANGGILAN DIBATALKAN",
            fg="#16A34A"
        )

        self.add_notification(
            f"CANCEL - Panggilan dari {room} telah dibatalkan."
        )

    def add_notification(self, message):

        time_now = datetime.now().strftime("%H:%M:%S")

        self.notification.config(state="normal")
        self.notification.insert(
            "end", f"[{time_now}] {message}\n"
        )
        self.notification.see("end")
        self.notification.config(state="disabled")

    def update_clock(self):

        current_time = datetime.now().strftime("%H:%M:%S")
        self.clock_label.config(text=current_time)

        self.window.after(1000, self.update_clock)

    def spin_ros(self):

        if rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.0)
            self.window.after(100, self.spin_ros)

    def run(self):

        try:
            self.window.mainloop()
        finally:
            self.destroy_node()


def main(args=None):

    rclpy.init(args=args)
    node = NurseGUI()

    try:
        node.run()
    finally:
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()

