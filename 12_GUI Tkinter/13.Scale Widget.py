
# Scale Widget in Tkinter
import tkinter as tk

# Create Main Window
root = tk.Tk()
root.title("Scale Widget")
root.geometry("700x650")



# Function to Show Scale Value
def show_value():
    print("Selected Value:", scale1.get())



# 1. Simple Scale
scale1 = tk.Scale(
    root,
    from_=0,
    to=100)

scale1.pack(pady=10)



# 2. Horizontal Scale
scale2 = tk.Scale(
    root,
    from_=0,
    to=50,
    orient="horizontal")

scale2.pack(pady=10)



# 3. Vertical Scale
scale3 = tk.Scale(
    root,
    from_=0,
    to=50,
    orient="vertical")

scale3.pack(pady=10)



# 4. Scale with Label
scale4 = tk.Scale(
    root,
    from_=1,
    to=10,
    label="Select Rating")

scale4.pack(pady=10)



# 5. Scale with Tick Marks
scale5 = tk.Scale(
    root,
    from_=0,
    to=100,
    orient="horizontal",
    tickinterval=20)

scale5.pack(pady=10)



# 6. Scale with Length
scale6 = tk.Scale(
    root,
    from_=0,
    to=100,
    orient="horizontal",
    length=300)

scale6.pack(pady=10)



# 7. Disabled Scale
scale7 = tk.Scale(
    root,
    from_=0,
    to=100,
    state="disabled")

scale7.pack(pady=10)



# 8. Button to Display Selected Value
button = tk.Button(
    root,
    text="Show Value",
    command=show_value)

button.pack(pady=20)



# Run the Window
root.mainloop()
