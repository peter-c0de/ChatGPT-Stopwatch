#!/usr/bin/python3

import tkinter as tk
import time
from datetime import datetime


class StopwatchApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ChatGPT's Stopwatch")
        self.root.geometry("380x260")
        self.root.resizable(False, False)
        self.root.configure(bg="black")

        # =========================
        # State
        # =========================
        self.running = False
        self.session_active = False

        self.session_start_perf = 0.0
        self.last_start_perf = 0.0

        self.active_time = 0.0

        # =========================
        # UI
        # =========================
        self.time_label = tk.Label(
            root,
            text="00:00.00",
            font=("Digital-7", 56),
            fg="#00FF00",
            bg="black"
        )
        self.time_label.pack(pady=30)

        btn_frame = tk.Frame(root, bg="black")
        btn_frame.pack()

        self.start_btn = tk.Button(
            btn_frame,
            text="Start",
            width=9,
            bg="black",
            fg="#00FF00",
            activebackground="black",
            activeforeground="#00FF00",
            highlightbackground="#00FF00",
            command=self.start
        )
        self.start_btn.grid(row=0, column=0, padx=6)

        self.pause_btn = tk.Button(
            btn_frame,
            text="Pause",
            width=9,
            bg="black",
            fg="#00FF00",
            activebackground="black",
            activeforeground="#00FF00",
            highlightbackground="#00FF00",
            command=self.pause_resume
        )
        self.pause_btn.grid(row=0, column=1, padx=6)

        self.stop_btn = tk.Button(
            btn_frame,
            text="Stop",
            width=9,
            bg="black",
            fg="#00FF00",
            activebackground="black",
            activeforeground="#00FF00",
            highlightbackground="#00FF00",
            command=self.stop
        )
        self.stop_btn.grid(row=0, column=2, padx=6)

    # =========================
    # Logging
    # =========================

    def log(self, message):
        with open("stopwatch.log", "a", encoding="utf-8") as f:
            ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"[{ts}] {message}\n")

    # =========================
    # Time Update
    # =========================

    def update_time(self):
        if self.running:
            now = time.perf_counter()
            total_active = self.active_time + (now - self.last_start_perf)

            minutes = int(total_active // 60)
            seconds = int(total_active % 60)
            ms = int((total_active - int(total_active)) * 100)

            self.time_label.config(
                text=f"{minutes:02d}:{seconds:02d}.{ms:02d}"
            )

            self.root.after(10, self.update_time)

    # =========================
    # Controls
    # =========================

    def start(self):
        if not self.session_active:
            self.session_start_perf = time.perf_counter()
            self.active_time = 0.0
            self.session_active = True
            self.log("START")

        if not self.running:
            self.last_start_perf = time.perf_counter()
            self.running = True
            self.pause_btn.config(text="Pause")
            self.update_time()

    def pause_resume(self):
        if not self.session_active:
            return

        now = time.perf_counter()

        if self.running:
            self.active_time += now - self.last_start_perf
            self.running = False
            self.pause_btn.config(text="Resume")
        else:
            self.last_start_perf = now
            self.running = True
            self.pause_btn.config(text="Pause")
            self.update_time()

    def stop(self):
        if not self.session_active:
            return

        now = time.perf_counter()

        if self.running:
            self.active_time += now - self.last_start_perf
            self.running = False

        total_time = now - self.session_start_perf
        pause_time = total_time - self.active_time

        self.log(
            f"STOP | Total: {total_time:.2f}s | "
            f"Active: {self.active_time:.2f}s | "
            f"Paused: {pause_time:.2f}s"
        )
        self.log("-" * 50)

        self.session_active = False
        self.active_time = 0.0
        self.time_label.config(text="00:00.00")
        self.pause_btn.config(text="Pause")


# =========================
# Run
# =========================

if __name__ == "__main__":
    root = tk.Tk()
    app = StopwatchApp(root)
    root.mainloop()

