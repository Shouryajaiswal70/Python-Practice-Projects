
# 🏦 MBI – Private Banking | ATM System

### A Beginner-Friendly Python GUI Project

A beginner-friendly ATM Simulation System built using **Python and Tkinter**. This desktop application allows users to log in, check their account balance, deposit money, withdraw money and manage basic banking operations.

---

## 📌 Project Overview

MBI – Private Banking is a simple desktop-based ATM simulation developed to practise Python fundamentals and understand how graphical user interfaces work using Tkinter.

The project combines Python dictionaries, functions, conditional statements and GUI components to create a basic banking experience with a clean and premium interface.

## ✨ Features

- Provides five demo customer accounts.
- Verifies account numbers and PINs.
- Displays the available account balance.
- Allows users to deposit money.
- Allows users to withdraw money.
- Validates transaction amounts.
- Handles insufficient balance.
- Updates the balance automatically.
- Provides a logout option.
- Displays transaction success and error messages.

## 🛠️ Technologies Used

- Python
- Tkinter
- Messagebox
- Dictionaries
- Functions
- Conditional Statements
- Loops
- Exception Handling

---

## 🏦 Demo Accounts

| Account Number | Name | PIN | Balance |
|:---|:---|---:|---:|
| 100101 | Rahul | 1212 | ₹10,000 |
| 100102 | Pankaj | 1234 | ₹1,00,000 |
| 1001034 | Manish | 2009 | ₹10,000 |
| 100201 | Saksham | 1001 | ₹1,000 |
| 1003041 | Karan | 8100 | ₹12.23 |

The customer details are stored using a nested Python dictionary.

```python
account = {
    100101: {"name": "rahul", "pin": 1212, "balance": 10000},
    100102: {"name": "pankaj", "pin": 1234, "balance": 100000},
    1001034: {"name": "manish", "pin": 2009, "balance": 10000},
    100201: {"name": "saksham", "pin": 1001, "balance": 1000},
    1003041: {"name": "karan", "pin": 8100, "balance": 12.23}
}
```

---

## 🐍 Python Code Overview

### 1. Importing Libraries

Tkinter is used to create the graphical interface, while `messagebox` displays alerts and transaction confirmations.

```python
import tkinter as tk
from tkinter import messagebox
```

### 2. Variables and Data Storage

The account dictionary stores customer details, while the session dictionary keeps track of the currently logged-in customer.

```python
session = {"account": None}
```

### 3. Functions and Login Verification

The `login()` function retrieves the account number and PIN entered by the user and verifies them against the stored account details.

```python
if acc in account and pin == account[acc]["pin"]:
    session["account"] = account[acc]
    dashboard()
```

### 4. Banking Operations

The `transaction()` function handles both deposits and withdrawals using conditional statements.

```python
# Deposit
if operation == "deposit":
    current["balance"] += amount

# Withdrawal
elif operation == "withdraw" and amount <= current["balance"]:
    current["balance"] -= amount
```

### 5. Input Validation and Exception Handling

The application checks for invalid amounts, insufficient balance and incorrect user inputs before processing transactions.

```python
if amount <= 0:
    messagebox.showerror("Error", "Enter a positive amount!")

elif amount > current["balance"]:
    messagebox.showerror("Error", "Insufficient balance!")
```

### 6. Dashboard and GUI Components

Tkinter labels, buttons and entry fields are used to create the banking dashboard and allow users to interact with the application.

```python
# Displays the updated account balance
balance_label.config(
    text=f"₹ {current['balance']:,.2f}"
)

# Clears the amount entry field
amount_entry.delete(0, tk.END)
```

---

## 🚀 How to Run

1. Install Python.
2. Download or clone this repository.
3. Open the `MBI-Private-Banking` folder in VS Code.
4. Run `MBI_ATM.py`.

## 🎯 Learning Purpose

This project was created to practise Python fundamentals and learn GUI development using Tkinter. It provided hands-on experience with nested dictionaries, functions, global variables, conditional statements, exception handling, user interactions and basic banking operations.

---

## 📂 Project Source Code

The code snippets above provide a brief overview of the Python concepts and logic used in this project.

**For the complete and original implementation, open:**

`MBI_ATM.py`

---

## ⚠️ Important Note

This is an educational ATM simulation project. It uses predefined demo accounts and stores balance changes in memory. No real banking transactions take place, and account balances reset when the application is closed.

---

**Created as a Python practice project.**
