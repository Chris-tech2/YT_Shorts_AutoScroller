import tkinter as tk
from tkinter import ttk
import threading
import time
import pyautogui

class ShortScrollerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("YT Shorts Auto Scroller v1")
        self.root.geometry("440x190")
        self.root.resizable(True, False)
        
        # Keep window on top so you can always see it
        self.root.attributes("-topmost", True)
        
        self.is_running = False
        self.scroll_thread = None
        self.original_duration = 60  # Saves the chosen number to reset back to
        
        self.create_widgets()
        
    def create_widgets(self):
        # Label
        lbl = ttk.Label(self.root, text="Video Duration (seconds):", font=("Arial", 10))
        lbl.pack(pady=(15, 2))
        
        # UP/DOWN Number Box (Spinbox)
        self.duration_spinbox = ttk.Spinbox(
            self.root, 
            from_=1, 
            to=300, 
            increment=1, 
            width=8, 
            justify="center"
        )
        self.duration_spinbox.set(str(self.original_duration)) 
        self.duration_spinbox.pack(pady=5)
        
        # Status Label
        self.status_lbl = ttk.Label(self.root, text="Status: Stopped", foreground="red", font=("Arial", 9, "bold"))
        self.status_lbl.pack(pady=5)
        
        # Buttons Container
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        self.start_btn = ttk.Button(btn_frame, text="Start", command=self.start_scroller)
        self.start_btn.grid(row=0, column=0, padx=5)
        
        self.stop_btn = ttk.Button(btn_frame, text="Stop", command=self.stop_scroller, state="disabled")
        self.stop_btn.grid(row=0, column=1, padx=5)

    def scroller_loop(self):
        # Countdown to let user switch to Chrome
        for i in range(6, 0, -1):
            if not self.is_running:
                return
            self.status_lbl.config(text=f"Starting in {i}s... Click Chrome!", foreground="orange")
            time.sleep(1)
            
        while self.is_running:
            self.status_lbl.config(text="Status: Running...", foreground="green")
            
            # Live countdown loop
            for current_remaining in range(self.original_duration, -1, -1):
                if not self.is_running:
                    return
                
                # Update the spinbox text seamlessly from the background thread
                self.duration_spinbox.config(state="normal")
                self.duration_spinbox.set(str(current_remaining))
                self.duration_spinbox.config(state="disabled")
                
                if current_remaining > 0:
                    time.sleep(1)
                
            # Trigger scroll when the countdown reaches 0
            if self.is_running:
                pyautogui.press('pagedown')
                time.sleep(2) # Brief delay to let the next video load

    def start_scroller(self):
        try:
            self.original_duration = int(self.duration_spinbox.get())
        except ValueError:
            self.status_lbl.config(text="Error: Enter a valid number!", foreground="red")
            return
            
        self.is_running = True
        self.start_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
        self.duration_spinbox.config(state="disabled")
        
        self.scroll_thread = threading.Thread(target=self.scroller_loop, daemon=True)
        self.scroll_thread.start()

    def stop_scroller(self):
        self.is_running = False
        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled")
        
        # Unlock the spinbox and reset it cleanly to the original target value
        self.duration_spinbox.config(state="normal")
        self.duration_spinbox.set(str(self.original_duration))
        self.status_lbl.config(text="Status: Stopped", foreground="red")

if __name__ == "__main__":
    root = tk.Tk()
    app = ShortScrollerApp(root)
    root.mainloop()
