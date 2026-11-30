
# Scrollbar Widget in Tkinter
import tkinter as tk

# Create Main Window
root = tk.Tk()
root.title("Scrollbar Widget")
root.geometry("700x650")


# 1. Scrollbar with Listbox
frame1 = tk.Frame(root)
frame1.pack(pady=20)

scrollbar1 = tk.Scrollbar(frame1)
scrollbar1.pack(side=tk.RIGHT, fill=tk.Y)

listbox = tk.Listbox(
    frame1,
    height=10,
    width=30,
    yscrollcommand=scrollbar1.set)

for i in range(1, 31):
    listbox.insert(tk.END, f"Item {i}")

listbox.pack(side=tk.LEFT)

scrollbar1.config(command=listbox.yview)


# 2. Scrollbar with Text Widget
frame2 = tk.Frame(root)
frame2.pack(pady=20)

scrollbar2 = tk.Scrollbar(frame2)
scrollbar2.pack(side=tk.RIGHT, fill=tk.Y)

text = tk.Text(
    frame2,
    width=40,
    height=8,
    yscrollcommand=scrollbar2.set)

for i in range(1, 41):
    text.insert(tk.END, f"This is Line {i}\n")

text.pack(side=tk.LEFT)

scrollbar2.config(command=text.yview)


# Run the Window
root.mainloop()
