
import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")
root.resizable(False, False)

# Display
entry = tk.Entry(
    root,
    font=("Arial", 24),
    borderwidth=5,
    relief="ridge",
    justify="right"
)
entry.pack(fill="both", padx=10, pady=10, ipady=10)

# Button functions
def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Button layout
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

# Create buttons
for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")

    for item in row:
        if item == "=":
            btn = tk.Button(
                frame, text=item, font=("Arial", 18),
                command=calculate, bg="lightgreen"
            )
        else:
            btn = tk.Button(
                frame, text=item, font=("Arial", 18),
                command=lambda x=item: click(x)
            )

        btn.pack(side="left", expand=True, fill="both")

# Clear button
clear_btn = tk.Button(
    root,
    text="CLEAR",
    font=("Arial", 16),
    command=clear,
    bg="tomato"
)
clear_btn.pack(fill="both", padx=10, pady=10)

# Run application
root.mainloop()
