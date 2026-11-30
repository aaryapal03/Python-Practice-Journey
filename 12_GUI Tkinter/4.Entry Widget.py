
# Entry Widget in Tkinter
import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Entry Widget")
root.geometry("700x650")


# Function to Get Input
def show_text():
    print("Entered Text:", entry1.get())



# 1. Simple Entry
entry1 = tk.Entry(root)
entry1.pack(pady=10)



# 2. Entry with Width
entry2 = tk.Entry(
    root,
    width=30
)
entry2.pack(pady=10)



# 3. Entry with Font
entry3 = tk.Entry(
    root,
    font=("Arial", 14)
)
entry3.pack(pady=10)



# 4. Entry with Background & Foreground
entry4 = tk.Entry(
    root,
    bg="lightyellow",
    fg="blue"
)
entry4.pack(pady=10)



# 5. Password Entry
entry5 = tk.Entry(
    root,
    show="*"
)
entry5.pack(pady=10)



# 6. Entry with Border
entry6 = tk.Entry(
    root,
    bd=5,
    relief="solid"
)
entry6.pack(pady=10)



# 7. Disabled Entry
entry7 = tk.Entry(
    root,
    state="disabled"
)
entry7.pack(pady=10)



# 8. Insert Default Text
entry8 = tk.Entry(root)
entry8.insert(0, "Enter your name")
entry8.pack(pady=10)



# 9. Button to Display Entered Text
button = tk.Button(
    root,
    text="Show Text",
    command=show_text
)
button.pack(pady=10)



# Run the Window
root.mainloop()
