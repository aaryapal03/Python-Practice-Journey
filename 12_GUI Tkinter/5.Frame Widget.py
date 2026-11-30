
# Frame Widget in Tkinter
import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Frame Widget")
root.geometry("700x600")


# 1. Simple Frame
frame1 = tk.Frame(root)

frame1.pack(pady=10)

tk.Label(frame1, text="Label inside Frame").pack()
tk.Button(frame1, text="Button").pack()


# 2. Frame with Border
frame2 = tk.Frame(
    root,
    bd=5,
    relief="solid"
)

frame2.pack(pady=10)

tk.Label(frame2, text="Frame with Border").pack(padx=20, pady=10)


# 3. Frame with Background Color
frame3 = tk.Frame(
    root,
    bg="lightblue",
    width=250,
    height=100
)

frame3.pack(pady=10)

tk.Label(
    frame3,
    text="Background Color Frame",
    bg="lightblue"
).pack(pady=20)


# 4. Frame with Fixed Size
frame4 = tk.Frame(
    root,
    width=250,
    height=120,
    bg="lightgreen"
)

frame4.pack(pady=10)

# Prevent frame from shrinking
frame4.pack_propagate(False)

tk.Label(
    frame4,
    text="Fixed Size Frame",
    bg="lightgreen"
).pack()


# 5. Multiple Widgets in One Frame
frame5 = tk.Frame(
    root,
    bd=3,
    relief="ridge"
)

frame5.pack(pady=20)

tk.Label(frame5, text="Name").grid(row=0, column=0, padx=10, pady=5)
tk.Entry(frame5).grid(row=0, column=1, padx=10, pady=5)

tk.Label(frame5, text="Age").grid(row=1, column=0, padx=10, pady=5)
tk.Entry(frame5).grid(row=1, column=1, padx=10, pady=5)

tk.Button(frame5, text="Submit").grid(
    row=2,
    column=0,
    columnspan=2,
    pady=10
)


# Run the Window
root.mainloop()
