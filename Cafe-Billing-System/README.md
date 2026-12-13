☕ Calm Cafe – Billing System

A Python-Based Cafe Billing Application

A desktop-based cafe billing application developed using Python and Tkinter. The application allows users to browse a cafe menu, select items, manage orders and generate bills with automatic GST calculation.

---

📌 Project Overview

Calm Cafe is a beginner-level Python GUI project designed to practise programming fundamentals through a practical, real-world-inspired application.

The project started with basic billing logic and was later developed into an interactive desktop application using Tkinter.

✨ Key Features

- ☕ Displays an interactive menu containing 8 cafe items.
- 🛒 Allows users to select items through a dropdown menu.
- 📋 Adds selected items to an order list.
- 🧮 Automatically calculates the subtotal.
- 🧾 Calculates 18% GST.
- 📄 Generates the final bill through a popup window.
- ⚠️ Displays warning messages when no item is selected or no items have been added.

🛠️ Technologies & Concepts Used

Technology / Concept| Application
Python| Core programming language
Tkinter| Desktop GUI development
Dictionaries| Storing menu items and prices
Lists| Managing selected items
Functions| Handling application operations
Loops| Displaying menu items and generating bills
Conditional Statements| Validating user selections

🍽️ Cafe Menu

The application includes the following 8 menu items:

Item| Price
Water| ₹30
Coffee| ₹49
Coke| ₹40
Fruit Juice| ₹29
Sandwich| ₹60
Pasta| ₹99
Noodles| ₹149
Pizza| ₹199

⚙️ How the Application Works

1. Menu Display: The application displays the available cafe items and their prices.
2. Item Selection: Users select an item from the dropdown menu.
3. Order Management: Selected items are added to the order list.
4. Subtotal Calculation: The application automatically updates the subtotal.
5. GST Calculation: An 18% GST is calculated on the subtotal.
6. Bill Generation: The final bill is displayed in a popup window.

💻 Understanding the Code

1. Menu Management Using a Dictionary

The cafe menu is stored in a Python dictionary, where each item is associated with its price.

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

2. Adding Items to the Order

The "add_item()" function retrieves the selected item, checks its availability in the menu and adds it to the order list.

def add_item():
    global total

    item = combo.get()

    if item in menu:
        total += menu[item]
        items.append(item)

        listbox.insert(
            tk.END,
            f"{item} - ₹{menu[item]}"
        )

        total_label.config(
            text=f"Subtotal: ₹{total}"
        )
    else:
        messagebox.showwarning(
            "Warning",
            "Select an item first!"
        )

3. GST and Final Bill Calculation

The application calculates 18% GST and adds it to the subtotal to generate the final bill.

gst = total * 0.18
bill = total + gst

The final bill is displayed using Tkinter's messagebox.

messagebox.showinfo("Final Bill", bill_text)

🚀 How to Run the Project

Follow these steps to run the application on your computer:

1. Install Python on your system.
2. Clone or download this repository.
3. Open the "Cafe-Billing-System" folder.
4. Run the following command in your terminal:

python cafe_billing_project.py

5. The Calm Cafe desktop application will launch.

📚 Learning Outcomes

Through this project, I gained practical experience in:

- Applying Python fundamentals to a practical application.
- Working with dictionaries and lists.
- Understanding functions and conditional logic.
- Building a desktop GUI using Tkinter.
- Managing user input and application operations.
- Implementing automatic calculations and bill generation.

👨‍💻 Project Information

Project Name: Calm Cafe – Billing System

Project Type: Python Beginner Project

Programming Language: Python

GUI Framework: Tkinter

Developer: Shourya Jaiswal

---

Built as part of my Python learning journey. Always learning, building and improving! ☕
