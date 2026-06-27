# Program Name: Assignment3.py
# Course: IT3883/Section W01 (52337)
# Student Name: Jonathan Cruz
# Assignment Number: Assignment 3
# Due Date: 06/26/2026
# Purpose:
# This program converts Miles per Gallon (MPG) into
# Kilometers per Liter (km/L) using a GUI.
# The answer updates automatically as the user types.
#
# Resources Used:
# Class notes, Python documentation, and ChatGPT for guidance.

import tkinter as tk

# Conversion function
def convert(*args):
    try:
        mpg = float(mpg_var.get())
        km_per_liter = mpg * 0.425143707
        result_var.set(f"{km_per_liter:.3f}")
    except:
        # If input is blank or invalid
        result_var.set("")


# Create main window
window = tk.Tk()
window.title("MPG to KM/L Converter")
window.geometry("350x180")

# Variables
mpg_var = tk.StringVar()
result_var = tk.StringVar()

# Update whenever text changes
mpg_var.trace_add("write", convert)

# Labels and Entry Boxes
title = tk.Label(window, text="Miles per Gallon to Kilometers per Liter",
                 font=("Arial", 12, "bold"))
title.pack(pady=10)

label1 = tk.Label(window, text="Miles per Gallon (MPG)")
label1.pack()

entry = tk.Entry(window, textvariable=mpg_var, width=20)
entry.pack()

label2 = tk.Label(window, text="Kilometers per Liter (km/L)")
label2.pack(pady=(10, 0))

output = tk.Label(window, textvariable=result_var,
                  font=("Arial", 12), fg="blue")
output.pack()

window.mainloop()
