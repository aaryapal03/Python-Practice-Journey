
# RadioButton Widget in Tkinter
import tkinter as tk

# Create Main Window
root = tk.Tk()
root.title("RadioButton Widget")
root.geometry("700x650")



# Variable
choice = tk.StringVar()
choice.set("None")



# Function to Show Selected Option
def show_selection():
    print("Selected Option:", choice.get())



# 1. Simple RadioButton
radio1 = tk.Radiobutton(
    root,
    text="Python",
    variable=choice,
    value="Python")

radio1.pack(pady=10)



# 2. Multiple RadioButtons
radio2 = tk.Radiobutton(
    root,
    text="Java",
    variable=choice,
    value="Java")

radio2.pack(pady=10)


radio3 = tk.Radiobutton(
    root,
    text="C++",
    variable=choice,
    value="C++")
radio3.pack(pady=10)



# 3. RadioButton with Font
radio4 = tk.Radiobutton(
    root,
    text="Font Example",
    variable=choice,
    value="Font",
    font=("Arial", 14))

radio4.pack(pady=10)



# 4. Background & Foreground

radio5 = tk.Radiobutton(
    root,
    text="Colored RadioButton",
    variable=choice,
    value="Color",
    bg="lightyellow",
    fg="blue")

radio5.pack(pady=10)



# 5. Disabled RadioButton

radio6 = tk.Radiobutton(
    root,
    text="Disabled",
    variable=choice,
    value="Disabled",
    state="disabled")

radio6.pack(pady=10)



# 6. RadioButton with Width
radio7 = tk.Radiobutton(
    root,
    text="Width Example",
    variable=choice,
    value="Width",
    width=20)

radio7.pack(pady=10)



# 7. RadioButton with Different Anchor
radio8 = tk.Radiobutton(
    root,
    text="Anchor Example",
    variable=choice,
    value="Anchor",
    width=20,
    anchor="w")

radio8.pack(pady=10)



# 8. Button to Show Selection
button = tk.Button(
    root,
    text="Show Selection",
    command=show_selection)

button.pack(pady=20)



# Run the Window
root.mainloop()
