
# Label Widget in Tkinter
import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Label Widget")
root.geometry("650x550")


# 1. Simple Label
label1 = tk.Label(root, text="Hello, Welcome to Tkinter!")
label1.pack(pady=10)


# 2. Label with Font
label2 = tk.Label(
    root,
    text="Font Example",
    font=("Arial", 16)
)
label2.pack(pady=10)


# 3. Label with Background and Foreground
label3 = tk.Label(
    root,
    text="Background & Foreground",
    bg="lightblue",
    fg="red"
)
label3.pack(pady=10)


# 4. Label with Width and Height
label4 = tk.Label(
    root,
    text="Width & Height",
    width=25,
    height=2,
    bg="yellow"
)
label4.pack(pady=10)


# 5. Label with Border
label5 = tk.Label(
    root,
    text="Border Example",
    bd=5,
    relief="solid"
)
label5.pack(pady=10)


# 6. Label with Different Relief Styles
tk.Label(root, text="Raised", relief="raised", bd=4).pack(pady=3)
tk.Label(root, text="Sunken", relief="sunken", bd=4).pack(pady=3)
tk.Label(root, text="Groove", relief="groove", bd=4).pack(pady=3)
tk.Label(root, text="Ridge", relief="ridge", bd=4).pack(pady=3)


# 7. Label Alignment
label6 = tk.Label(
    root,
    text="Left Alignment",
    width=30,
    anchor="w",
    bg="lightgreen"
)
label6.pack(pady=10)


# 8. Label with Padding
label7 = tk.Label(
    root,
    text="Padding Example",
    padx=20,
    pady=10,
    bg="pink"
)
label7.pack(pady=10)


# Run the Window
root.mainloop()
