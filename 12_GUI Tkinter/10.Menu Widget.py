
# Menu Widget in Tkinter
import tkinter as tk

# Create Main Window
root = tk.Tk()
root.title("Menu Widget")
root.geometry("700x500")



# Functions
def new_file():
    print("New File Created")

def open_file():
    print("File Opened")

def save_file():
    print("File Saved")

def copy_text():
    print("Copy Selected")

def paste_text():
    print("Paste Selected")

def about():
    print("Tkinter Menu Example")



# Create Menu Bar
menu_bar = tk.Menu(root)

root.config(menu=menu_bar)



# File Menu
file_menu = tk.Menu(menu_bar, tearoff=0)

menu_bar.add_cascade(label="File", menu=file_menu)

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)

file_menu.add_separator()

file_menu.add_command(label="Exit", command=root.quit)



# Edit Menu
edit_menu = tk.Menu(menu_bar, tearoff=0)

menu_bar.add_cascade(label="Edit", menu=edit_menu)

edit_menu.add_command(label="Copy", command=copy_text)
edit_menu.add_command(label="Paste", command=paste_text)



# Help Menu
help_menu = tk.Menu(menu_bar, tearoff=0)

menu_bar.add_cascade(label="Help", menu=help_menu)

help_menu.add_command(label="About", command=about)



# Submenu
theme_menu = tk.Menu(file_menu, tearoff=0)

file_menu.add_cascade(label="Themes", menu=theme_menu)

theme_menu.add_command(label="Light Theme")
theme_menu.add_command(label="Dark Theme")



# Run the Window
root.mainloop()
