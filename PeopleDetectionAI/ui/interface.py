from __future__ import annotations

import threading
import tkinter as tk
from tkinter import ttk
from typing import Any

import cv2
import numpy as np
from PIL import Image, ImageTk


class PeopleDetectionUI:
    """Interface gráfica simples com Tkinter para exibir vídeo e status."""

    def __init__(self, window_title: str = "PeopleDetectionAI", width: int = 900, height: int = 700) -> None:
        self.window_title = window_title
        self.width = width
        self.height = height
        self.root = tk.Tk()
        self.root.title(window_title)
        self.root.geometry(f"{width}x{height}")
        self.root.configure(bg="#1f1f1f")
        self._build_layout()
        self._frame: np.ndarray | None = None
        self._running = False
        self._thread: threading.Thread | None = None

    def _build_layout(self) -> None:
        self.left_frame = ttk.Frame(self.root, padding=10)
        self.left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.video_label = ttk.Label(self.left_frame)
        self.video_label.pack(fill=tk.BOTH, expand=True)

        self.right_frame = ttk.Frame(self.root, padding=10)
        self.right_frame.pack(side=tk.RIGHT, fill=tk.Y)

        self.status_var = tk.StringVar(value="Pronto")
        ttk.Label(self.right_frame, text="Status", font=("Segoe UI", 12, "bold")).pack(anchor=tk.W)
        ttk.Label(self.right_frame, textvariable=self.status_var, wraplength=240).pack(anchor=tk.W, pady=(0, 10))

        ttk.Label(self.right_frame, text="Resumo", font=("Segoe UI", 12, "bold")).pack(anchor=tk.W)
        self.summary_var = tk.StringVar(value="Câmera: aguardando\nFPS: --")
        ttk.Label(self.right_frame, textvariable=self.summary_var, wraplength=240, justify=tk.LEFT).pack(anchor=tk.W)

        self.start_button = ttk.Button(self.right_frame, text="Iniciar", command=self.start)
        self.start_button.pack(anchor=tk.W, pady=(10, 0))
        self.stop_button = ttk.Button(self.right_frame, text="Parar", command=self.stop)
        self.stop_button.pack(anchor=tk.W, pady=(5, 0))

    def set_frame(self, frame: np.ndarray, status: str, summary: str) -> None:
        self._frame = frame
        self.status_var.set(status)
        self.summary_var.set(summary)
        self._refresh_video()

    def _refresh_video(self) -> None:
        if self._frame is None:
            return
        rgb_frame = cv2.cvtColor(self._frame, cv2.COLOR_BGR2RGB)
        image = Image.fromarray(rgb_frame)
        image = image.resize((640, 480), Image.Resampling.LANCZOS)
        photo = ImageTk.PhotoImage(image=image)
        self.video_label.configure(image=photo)
        self.video_label.image = photo

    def start(self) -> None:
        if self._running:
            return
        self._running = True
        self._thread = threading.Thread(target=self._run_loop, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._running = False

    def _run_loop(self) -> None:
        while self._running:
            if self._frame is not None:
                self.root.update_idletasks()
                self.root.update()
            else:
                self.root.update_idletasks()
                self.root.update()

    def run(self) -> None:
        self.root.mainloop()
