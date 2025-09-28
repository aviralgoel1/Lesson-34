import tkinter as tk

def inches_to_cm():
    """Convert the value for Inches to Centimeters and insert the
    result into lbl_result.
    """
    inches = ent_length.get()
    cm = float(inches) * 2.54
    lbl_result["text"] = f"{round(cm, 2)} cm"

# Set-up the window
window = tk.Tk()
window.title("Length Converter")
window.resizable(width=False, height=False)

# Create the Fahrenheit entry frame with an Entry
# widget and label in it
frm_entry = tk.Frame(master=window)
ent_length = tk.Entry(master=frm_entry, width=10)
lbl_temp = tk.Label(master=frm_entry, text="\ninches")

# Layout the temperature Entry and Label in frm_entry
# using the .grid() geometry manager
ent_length.grid(row=0, column=0, sticky="e")
lbl_temp.grid(row=0, column=1, sticky="w")

# Create the conversion Button and result display Label
btn_convert = tk.Button(
    master=window,
    text="-->",
    command=inches_to_cm
    )
lbl_result = tk.Label(master=window, text="\ncm")

# Set-up the layout using the .grid() geometry manager
frm_entry.grid(row=0, column=0, padx=10)
btn_convert.grid(row=0, column=1, pady=10)
lbl_result.grid(row=0, column=2, padx=10)

# Run the application
window.mainloop()