
# ☕ Calm Cafe - Billing System

### A Beginner-Friendly Python GUI Project

A beginner-friendly Cafe Billing System built using **Python and Tkinter**. This desktop application allows customers to select cafe items, manage their orders, calculate bills and generate a final receipt.

---

## 📌 Project Overview

Calm Cafe is a simple desktop-based billing application developed to practise Python fundamentals and understand how graphical user interfaces work using Tkinter.

The project combines Python data structures, functions, conditional statements and GUI components to create a basic cafe billing experience.

## ✨ Features

- Displays an 8-item cafe menu.
- Allows customers to select items.
- Adds selected items to the order list.
- Calculates the subtotal automatically.
- Calculates 18% GST.
- Generates the final bill.

## 🛠️ Technologies Used

- Python
- Tkinter
- Dictionaries
- Lists
- Functions
- Loops
- Conditional Statements

---

## 🍽️ Menu

| Item | Price |
|:---|---:|
| Water | ₹30 |
| Coffee | ₹49 |
| Coke | ₹40 |
| Fruit Juice | ₹29 |
| Sandwich | ₹60 |
| Pasta | ₹99 |
| Noodles | ₹149 |
| Pizza | ₹199 |

The menu items and their prices are stored using a Python dictionary.

```python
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
```

---

## 🐍 Python Code Overview

### 1. Importing Libraries

Tkinter is used to create the graphical interface, while `ttk` and `messagebox` provide additional GUI components and popup messages.

```python
import tkinter as tk
from tkinter import ttk, messagebox
```

### 2. Variables and Lists

Variables and lists keep track of the total amount and selected menu items.

```python
total = 0
items = []
```

### 3. Functions and Item Selection

The `add_item()` function retrieves the selected item from the dropdown and checks whether it exists in the menu.

```python
def add_item():
    global total

    item = combo.get()

    if item in menu:
        total += menu[item]
        items.append(item)
```

### 4. Order Management

The selected items are displayed in the order list, and the subtotal is updated automatically.

```python
listbox.insert(
    tk.END,
    f"{item} - ₹{menu[item]}"
)

total_label.config(
    text=f"Subtotal: ₹{total}"
)
```

### 5. GST and Bill Calculation

The application calculates 18% GST and adds it to the subtotal to determine the final bill.

```python
gst = total * 0.18
bill = total + gst
```

### 6. Loops and Bill Generation

A loop processes the selected items and helps prepare the final bill.

```python
bill_text = "CALM CAFE\n"

for item in items:
    bill_text += f"{item} - ₹{menu[item]}\n"

bill_text += f"\nSubtotal: ₹{total}"
bill_text += f"\nGST (18%): ₹{gst:.2f}"
bill_text += f"\nTotal: ₹{bill:.2f}"

messagebox.showinfo("Final Bill", bill_text)
```

---

## 🚀 How to Run

1. Install Python.
2. Download or clone this repository.
3. Open the `Cafe-Billing-System` folder in VS Code.
4. Run `cafe_billing_project.py`.

## 🎯 Learning Purpose

This project was created to practise Python fundamentals and learn GUI development using Tkinter. It provided hands-on experience with dictionaries, lists, functions, loops, conditional statements, user interactions and basic billing calculations.

---

## 📂 Project Source Code

The code snippets above provide a brief overview of the Python concepts and logic used in this project.

**For the complete and original implementation, open:**

`cafe_billing_project.py`

---

**Created as a Python practice project.**
