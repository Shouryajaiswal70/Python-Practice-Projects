
import tkinter as tk
from tkinter import ttk, messagebox

# Menu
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

total = 0
items = []

# Add Item
def add_item():
    global total

    item = combo.get()

    if item in menu:
        total += menu[item]
        items.append(item)

        listbox.insert(tk.END, f"{item} - ₹{menu[item]}")
        total_label.config(text=f"Subtotal: ₹{total}")

    else:
        messagebox.showwarning("Warning", "Select an item first!")


# Generate Bill
def generate_bill():
    if total == 0:
        messagebox.showwarning("Warning", "No items added!")
        return

    gst = total * 0.18
    bill = total + gst

    bill_text = "CALM CAFE\n"
    bill_text += "-" * 25 + "\n"

    for item in items:
        bill_text += f"{item} - ₹{menu[item]}\n"

    bill_text += "-" * 25 + "\n"
    bill_text += f"Subtotal: ₹{total}\n"
    bill_text += f"GST (18%): ₹{gst:.2f}\n"
    bill_text += f"Total Bill: ₹{bill:.2f}"

    messagebox.showinfo("Final Bill", bill_text)


# Main Window
root = tk.Tk()
root.title("Calm Cafe")
root.geometry("500x650")
root.config(bg="#F5EFE6")

# Heading
tk.Label(
    root, text="CALM CAFE",
    font=("Georgia", 24, "bold"),
    bg="#D8C3A5", fg="#5C4635",
    pady=15
).pack(fill="x")

# Menu
tk.Label(
    root, text="OUR MENU",
    font=("Arial", 16, "bold"),
    bg="#F5EFE6", fg="#5C4635"
).pack(pady=10)

menu_text = ""

for item, price in menu.items():
    menu_text += f"{item} - ₹{price}\n"

tk.Label(
    root, text=menu_text,
    font=("Arial", 12),
    bg="#F5EFE6", fg="#5C4635"
).pack()

# Dropdown
tk.Label(
    root, text="Choose Your Item",
    font=("Arial", 12, "bold"),
    bg="#F5EFE6", fg="#5C4635"
).pack(pady=10)

combo = ttk.Combobox(
    root, values=list(menu.keys()),
    state="readonly"
)
combo.pack()

# Add Button
tk.Button(
    root, text="Add Item",
    command=add_item,
    bg="#A98467", fg="white"
).pack(pady=10)

# Order List
listbox = tk.Listbox(root, height=7, width=35)
listbox.pack(pady=10)

# Subtotal
total_label = tk.Label(
    root, text="Subtotal: ₹0",
    font=("Arial", 14, "bold"),
    bg="#F5EFE6", fg="#5C4635"
)
total_label.pack(pady=10)

# Bill Button
tk.Button(
    root, text="Generate Bill",
    command=generate_bill,
    bg="#5C4635", fg="white",
    font=("Arial", 12, "bold")
).pack(pady=10)

root.mainloop()
