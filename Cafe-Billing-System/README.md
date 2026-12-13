☕ Calm Cafe - Billing System

A beginner-friendly Cafe Billing System built using Python and Tkinter.

Features

- Displays an 8-item cafe menu.
- Allows customers to select items.
- Adds selected items to the order list.
- Calculates the subtotal automatically.
- Calculates 18% GST.
- Generates the final bill.

Technologies Used

- Python
- Tkinter
- Dictionaries
- Lists
- Functions
- Loops
- Conditional Statements

Importing Libraries

import tkinter as tk
from tkinter import ttk, messagebox

Menu

The cafe menu is stored using a Python dictionary, where each item has its corresponding price.

menu = {
    "Water": 30,
    "Coffee": 49,
    "Coke": 40,
    "Fruit Juice": 29,
    "Sandwich": 60,
    "Pasta": 99,
    "Noodles": 149,
    "Pizza": 199
}

Variables and Data Storage

total = 0
items = []

Item Selection and Order Management

The selected item is retrieved from the dropdown menu, checked against the dictionary, and added to the order list.

item = combo.get()

if item in menu:
    total += menu[item]
    items.append(item)

Subtotal Calculation

listbox.insert(
    tk.END,
    f"{item} - ₹{menu[item]}"
)

total_label.config(
    text=f"Subtotal: ₹{total}"
)

GST and Final Bill Calculation

The application calculates 18% GST and adds it to the subtotal to generate the final bill.

gst = total * 0.18
bill = total + gst

Bill Generation

The selected items are processed using a loop, and the final bill is displayed using a message box.

for item in items:
    bill_text += f"{item} - ₹{menu[item]}\n"

messagebox.showinfo("Final Bill", bill_text)

How to Run

1. Install Python.
2. Download "cafe_billing_project.py".
3. Open the file in VS Code.
4. Run the program.

Learning Purpose

This project was created to practise Python fundamentals and learn GUI development using Tkinter.

---

Created as a Python practice project.
