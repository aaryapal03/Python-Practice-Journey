
# Spinbox Widget in Tkinter
import tkinter as tk

# Create Main Window
root = tk.Tk()
root.title("Spinbox Widget")
root.geometry("700x650")



# Function to Show Selected Value
def show_value():
    print("Selected Value:", spinbox1.get())



# 1. Simple Spinbox
spinbox1 = tk.Spinbox(
    root,
    from_=1,
    to=10
)

spinbox1.pack(pady=10)



# 2. Spinbox with Width
spinbox2 = tk.Spinbox(
    root,
    from_=0,
    to=100,
    width=10
)

spinbox2.pack(pady=10)



# 3. Spinbox with Font
spinbox3 = tk.Spinbox(
    root,
    from_=1,
    to=20,
    font=("Arial", 14)
)

spinbox3.pack(pady=10)



# 4. Spinbox with Background & Foreground
spinbox4 = tk.Spinbox(
    root,
    from_=1,
    to=10,
    bg="lightyellow",
    fg="blue"
)

spinbox4.pack(pady=10)



# 5. Spinbox with Increment
spinbox5 = tk.Spinbox(
    root,
    from_=0,
    to=100,
    increment=5
)

spinbox5.pack(pady=10)



# 6. Spinbox with Fixed Values
spinbox6 = tk.Spinbox(
    root,
    values=("Python", "Java", "C++", "JavaScript")
)

spinbox6.pack(pady=10)


# 7. Disabled Spinbox
spinbox7 = tk.Spinbox(
    root,
    from_=1,
    to=10,
    state="disabled"
)

spinbox7.pack(pady=10)



# 8. Button to Display Selected Value
button = tk.Button(
    root,
    text="Show Value",
    command=show_value
)

button.pack(pady=20)



# Run the Window
root.mainloop()
