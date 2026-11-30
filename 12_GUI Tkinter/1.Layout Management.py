
# Layout Management in Tkinter
# Methods: pack(), grid(), place()

import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Layout Management")
root.geometry("500x500")


# 1. pack()
# Arranges widgets vertically or horizontally
label1 = tk.Label(root, text="Using pack()", bg="lightblue")
label1.pack()

label2 = tk.Label(root, text="Second Label", bg="lightgreen")
label2.pack()


# 2. grid()
# Arranges widgets in rows and columns
label3 = tk.Label(root, text="Name")
label3.grid(row=0, column=0, padx=10, pady=10)

entry1 = tk.Entry(root)
entry1.grid(row=0, column=1)

label4 = tk.Label(root, text="Age")
label4.grid(row=1, column=0)

entry2 = tk.Entry(root)
entry2.grid(row=1, column=1)


# 3. place()
# Places widgets using x and y coordinates
label5 = tk.Label(root, text="Using place()", bg="yellow")
label5.place(x=300, y=200)

button = tk.Button(root, text="Click Me")
button.place(x=320, y=240)

# Run the application
root.mainloop()
