
# Button Widget in Tkinter
import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Button Widget")
root.geometry("700x600")



# Function for Button Command
def message():
    print("Button Clicked!")



# 1. Simple Button
button1 = tk.Button(root, text="Simple Button")
button1.pack(pady=10)



# 2. Button with Command
button2 = tk.Button(
    root,
    text="Click Me",
    command=message
)
button2.pack(pady=10)



# 3. Button with Font
button3 = tk.Button(
    root,
    text="Font Example",
    font=("Arial", 14)
)
button3.pack(pady=10)



# 4. Button with Background & Foreground
button4 = tk.Button(
    root,
    text="Colored Button",
    bg="lightblue",
    fg="red"
)
button4.pack(pady=10)



# 5. Button with Width & Height
button5 = tk.Button(
    root,
    text="Size Example",
    width=20,
    height=2
)
button5.pack(pady=10)



# 6. Button with Border
button6 = tk.Button(
    root,
    text="Border Button",
    bd=5,
    relief="raised"
)
button6.pack(pady=10)



# 7. Disabled Button
button7 = tk.Button(
    root,
    text="Disabled",
    state="disabled"
)
button7.pack(pady=10)



# 8. Active Background & Foreground
button8 = tk.Button(
    root,
    text="Hover Button",
    activebackground="green",
    activeforeground="white"
)
button8.pack(pady=10)



# 9. Button with Cursor
button9 = tk.Button(
    root,
    text="Cursor Example",
    cursor="hand2"
)
button9.pack(pady=10)



# Run the Window
root.mainloop()
