
# Progressbar Widget in Tkinter
import tkinter as tk
from tkinter import ttk

# Create Main Window
root = tk.Tk()
root.title("Progressbar Widget")
root.geometry("700x600")



# Function to Increase Progress

def start_progress():
    progress["value"] = 0

    for i in range(101):
        progress["value"] = i
        root.update_idletasks()
        root.after(30)



# Function to Reset Progress
def reset_progress():
    progress["value"] = 0



# 1. Simple Progressbar
progress = ttk.Progressbar(
    root,
    orient="horizontal",
    length=400,
    mode="determinate")

progress.pack(pady=20)



# 2. Progressbar with Maximum Value
progress["maximum"] = 100



# 3. Buttons
start_button = tk.Button(
    root,
    text="Start Progress",
    command=start_progress)

start_button.pack(pady=10)


reset_button = tk.Button(
    root,
    text="Reset",
    command=reset_progress)

reset_button.pack(pady=10)



# 4. Indeterminate Progressbar
progress2 = ttk.Progressbar(
    root,
    orient="horizontal",
    length=400,
    mode="indeterminate")

progress2.pack(pady=30)



# Buttons for Indeterminate Progressbar
start_loading = tk.Button(
    root,
    text="Start Loading",
    command=progress2.start)

start_loading.pack(pady=5)


stop_loading = tk.Button(
    root,
    text="Stop Loading",
    command=progress2.stop)

stop_loading.pack(pady=5)



# Run the Window
root.mainloop()
