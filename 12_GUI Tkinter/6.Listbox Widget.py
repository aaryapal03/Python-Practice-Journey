
# Listbox Widget in Tkinter
import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Listbox Widget")
root.geometry("700x650")



# Function to Show Selected Item
def show_item():
    selected = listbox.get(tk.ACTIVE)
    print("Selected Item:", selected)



# Function to Add New Item
def add_item():
    listbox.insert(tk.END, "New Item")



# Function to Delete Selected Item
def delete_item():
    selected = listbox.curselection()

    if selected:
        listbox.delete(selected)



# 1. Simple Listbox
listbox = tk.Listbox(root)
listbox.pack(pady=10)



# 2. Insert Items
listbox.insert(tk.END, "Python")
listbox.insert(tk.END, "Java")
listbox.insert(tk.END, "C")
listbox.insert(tk.END, "C++")
listbox.insert(tk.END, "JavaScript")



# 3. Listbox with Width & Height
listbox.config(
    width=30,
    height=8)



# 4. Background & Foreground
listbox.config(
    bg="lightyellow",
    fg="blue")



# 5. Font
listbox.config(
    font=("Arial", 12))



# 6. Multiple Selection
listbox.config(
    selectmode=tk.MULTIPLE)



# 7. Buttons
tk.Button(
    root,
    text="Show Selected",
    command=show_item
).pack(pady=5)

tk.Button(
    root,
    text="Add Item",
    command=add_item
).pack(pady=5)

tk.Button(
    root,
    text="Delete Selected",
    command=delete_item
).pack(pady=5)



# Run the Window
root.mainloop()
