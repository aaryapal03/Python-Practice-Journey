
# CheckButton Widget in Tkinter
import tkinter as tk

# Create Main Window
root = tk.Tk()
root.title("CheckButton Widget")
root.geometry("700x650")



# Variables
python_var = tk.IntVar()
java_var = tk.IntVar()
cpp_var = tk.IntVar()



# Function to Show Selected Options
def show_selection():

    print("Selected Courses:")

    if python_var.get():
        print("Python")

    if java_var.get():
        print("Java")

    if cpp_var.get():
        print("C++")

    if not (python_var.get() or java_var.get() or cpp_var.get()):
        print("No Course Selected")



# 1. Simple CheckButton
check1 = tk.Checkbutton(
    root,
    text="Python",
    variable=python_var)

check1.pack(pady=10)



# 2. Multiple CheckButtons
check2 = tk.Checkbutton(
    root,
    text="Java",
    variable=java_var)

check2.pack(pady=10)


check3 = tk.Checkbutton(
    root,
    text="C++",
    variable=cpp_var)

check3.pack(pady=10)



# 3. CheckButton with Font
check4 = tk.Checkbutton(
    root,
    text="Font Example",
    font=("Arial", 14))

check4.pack(pady=10)



# 4. Background & Foreground
check5 = tk.Checkbutton(
    root,
    text="Colored CheckButton",
    bg="lightyellow",
    fg="blue")

check5.pack(pady=10)



# 5. Disabled CheckButton
check6 = tk.Checkbutton(
    root,
    text="Disabled",
    state="disabled")

check6.pack(pady=10)



# 6. CheckButton with Width
check7 = tk.Checkbutton(
    root,
    text="Width Example",
    width=20)

check7.pack(pady=10)



# 7. Button to Show Selection
button = tk.Button(
    root,
    text="Show Selection",
    command=show_selection)

button.pack(pady=20)



# Run the Window
root.mainloop()
