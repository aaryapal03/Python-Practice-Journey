
# Practice Programs using Tkinter
import tkinter as tk
from tkinter import ttk



# 1. Hello World App
root = tk.Tk()
root.title("Tkinter Practice Programs")
root.geometry("450x650")



# 2. Hello Message
tk.Label(
    root,
    text="Welcome to Tkinter",
    font=("Arial", 16)
).pack(pady=10)



# 3. Display Name
def show_name():
    result1.config(text="Hello " + name_entry.get())

tk.Label(root, text="Enter Name").pack()

name_entry = tk.Entry(root)
name_entry.pack()

tk.Button(
    root,
    text="Show Name",
    command=show_name
).pack(pady=5)

result1 = tk.Label(root, text="")
result1.pack()



# 4. Addition Calculator
def add():
    num1 = int(entry1.get())
    num2 = int(entry2.get())
    result2.config(text=f"Sum = {num1 + num2}")

tk.Label(root, text="First Number").pack()

entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="Second Number").pack()

entry2 = tk.Entry(root)
entry2.pack()

tk.Button(
    root,
    text="Add",
    command=add
).pack(pady=5)

result2 = tk.Label(root, text="")
result2.pack()



# 5. Course Selection
tk.Label(root, text="Select Course").pack()

course = ttk.Combobox(
    root,
    values=["Python", "Java", "C++"]
)

course.current(0)

course.pack(pady=5)



# 6. Gender Selection
gender = tk.StringVar()

tk.Label(root, text="Select Gender").pack()

tk.Radiobutton(
    root,
    text="Male",
    variable=gender,
    value="Male"
).pack()

tk.Radiobutton(
    root,
    text="Female",
    variable=gender,
    value="Female"
).pack()



# 7. Accept Terms
agree = tk.IntVar()

tk.Checkbutton(
    root,
    text="I Accept Terms & Conditions",
    variable=agree
).pack(pady=10)



# 8. Volume Scale
tk.Label(root, text="Volume").pack()

volume = tk.Scale(
    root,
    from_=0,
    to=100,
    orient="horizontal"
)

volume.pack()



# 9. Age Spinbox
tk.Label(root, text="Age").pack()

age = tk.Spinbox(
    root,
    from_=18,
    to=60
)

age.pack()



# 10. Submit Details
def submit():

    print("Name :", name_entry.get())
    print("Course :", course.get())
    print("Gender :", gender.get())
    print("Age :", age.get())
    print("Volume :", volume.get())
    print("Accepted :", agree.get())

tk.Button(
    root,
    text="Submit",
    command=submit,
    bg="lightblue"
).pack(pady=20)



# Run Window
root.mainloop()
