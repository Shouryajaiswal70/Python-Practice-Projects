
import tkinter as tk
from tkinter import messagebox

# Account Details
account = {
    100101: {"name": "Radha", "pin": 1212, "balance": 10000},
    100102: {"name": "Parthasarthi", "pin": 1234, "balance": 100000},
    1001034: {"name": "Rukmini", "pin": 2009, "balance": 10000},
    100201: {"name": "Keshav", "pin": 1001, "balance": 1000},
    1003041: {"name": "Krsna", "pin": 8100, "balance": 12.23}
}

# Window and Theme
root = tk.Tk()
root.title("MBI - Private Banking")
root.geometry("460x580")
root.configure(bg="#111111")

gold, white, grey = "#D6B879", "#F4F0E8", "#A9A39A"
black, card = "#111111", "#222222"

session = {"account": None}


# Reusable Design Functions
def label(text, size, color, font="Arial", pady=5):
    tk.Label(root, text=text, font=(font, size),
             bg=black, fg=color).pack(pady=pady)


def button(text, command, dark=False):
    tk.Button(root, text=text, command=command,
              bg=card if dark else gold,
              fg=white if dark else black,
              font=("Arial", 10, "bold"),
              relief="flat", width=25, pady=9).pack(pady=5)


def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()


# Banking Operations
def check_balance():
    messagebox.showinfo("Balance",
                        f"₹ {session['account']['balance']:,.2f}")


def transaction(operation):
    try:
        amount = float(amount_entry.get())
        current = session["account"]

        if amount <= 0:
            messagebox.showerror("Error", "Enter a positive amount!")
            return

        if operation == "deposit":
            current["balance"] += amount

        elif amount <= current["balance"]:
            current["balance"] -= amount

        else:
            messagebox.showerror("Error", "Insufficient balance!")
            return

        balance_label.config(text=f"₹ {current['balance']:,.2f}")
        amount_entry.delete(0, tk.END)
        messagebox.showinfo("Success", f"{operation.title()} successful!")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid amount!")


# Dashboard
def dashboard():
    clear_screen()
    current = session["account"]

    label("MBI", 32, gold, "Georgia", 20)
    label("PRIVATE BANKING", 9, grey)
    label(f"Welcome, {current['name']}", 18, white, "Georgia", 20)

    tk.Label(root, text="AVAILABLE BALANCE", bg=card,
             fg=grey, font=("Arial", 9), width=35, pady=15).pack()

    global balance_label, amount_entry

    balance_label = tk.Label(
        root, text=f"₹ {current['balance']:,.2f}",
        font=("Georgia", 24), bg=card, fg=gold,
        width=25, pady=15
    )
    balance_label.pack(pady=(0, 20))

    label("ENTER AMOUNT", 9, white)

    amount_entry = tk.Entry(root, font=("Arial", 13),
                            justify="center", bg=card,
                            fg=white, insertbackground=white,
                            relief="flat")
    amount_entry.pack(pady=12, ipady=9, padx=60, fill="x")

    button("CHECK BALANCE", check_balance)
    button("DEPOSIT MONEY", lambda: transaction("deposit"))
    button("WITHDRAW MONEY", lambda: transaction("withdraw"))
    button("LOGOUT", login_screen, True)


# Login
def login():
    try:
        acc = int(acc_entry.get())
        pin = int(pin_entry.get())

        if acc in account and pin == account[acc]["pin"]:
            session["account"] = account[acc]
            dashboard()
        else:
            messagebox.showerror("Login Failed", "Invalid account or PIN!")

    except ValueError:
        messagebox.showerror("Error", "Enter valid login details!")


# Login Screen
def login_screen():
    clear_screen()

    label("MBI", 36, gold, "Georgia", 20)
    label("PRIVATE BANKING", 10, grey)
    label("Welcome Back", 20, white, "Georgia", 20)

    label("ACCOUNT NUMBER", 10, white)

    global acc_entry, pin_entry

    acc_entry = tk.Entry(root, font=("Arial", 13), bg=card,
                         fg=white, insertbackground=white,
                         relief="flat", justify="center")
    acc_entry.pack(pady=8, ipady=9, padx=60, fill="x")

    label("PIN", 10, white)

    pin_entry = tk.Entry(root, font=("Arial", 13), bg=card,
                         fg=white, insertbackground=white,
                         relief="flat", justify="center", show="*")
    pin_entry.pack(pady=8, ipady=9, padx=60, fill="x")

    button("LOGIN", login)
    label("SECURE  •  SIMPLE  •  PRIVATE", 9, grey, pady=15)


# Start Application
login_screen()
root.mainloop()
