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

CONVERSION_RATE = 0.425143707

def convert(*args):
    user_input = mpg_var.get()

    try:
        mpg = float(user_input)
        km_liter = mpg * CONVERSION_RATE
        result_var.set(f"{km_liter:.3f}")
    except ValueError:
        result_var.set("")

window = tk.Tk()
window.title("MPG to KM/L Converter")
window.geometry("400x200")

mpg_var = tk.StringVar()
result_var = tk.StringVar()

mpg_var.trace_add("write", convert)

title_label = tk.Label(
    window,
    text="MPG to KM/L Converter",
    font=("Arial", 14, "bold")
)
title_label.pack(pady=10)

mpg_label = tk.Label(window, text="Miles per Gallon:")
mpg_label.pack()

mpg_entry = tk.Entry(window, textvariable=mpg_var, width=25)
mpg_entry.pack()

result_label = tk.Label(window, text="Kilometers per Liter:")
result_label.pack(pady=(10, 0))

result_entry = tk.Entry(window, textvariable=result_var, width=25, state="readonly")
result_entry.pack()

window.mainloop()
