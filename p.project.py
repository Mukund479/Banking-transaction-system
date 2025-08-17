import tkinter as tk
from tkinter import messagebox
import json
import os
import random

DATA_FILE = "bank_accounts.json"

def generate_account_number(existing):
    while True:
        acc_no = str(random.randint(10000000, 99999999))  # 8-digit number
        if acc_no not in existing:
            return acc_no

class BankSystem:
    def __init__(self):
        self.accounts = self.load_data()
        self.current_account = None

    def load_data(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r") as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return {}
        else:
            return {}

    def save_data(self):
        with open(DATA_FILE, "w") as f:
            json.dump(self.accounts, f, indent=4)

    def create_account(self, fullname, pin):
        acc_no = generate_account_number(self.accounts)
        self.accounts[acc_no] = {
            "fullname": fullname,
            "pin": pin,
            "balance": 0.0
        }
        self.save_data()
        return acc_no

    def login(self, acc_no, pin):
        acc = self.accounts.get(acc_no)
        if acc and acc["pin"] == pin:
            self.current_account = acc_no
            return True
        return False

    def get_account_info(self):
        if not self.current_account:
            return None
        acc = self.accounts[self.current_account]
        return {
            "Account Number": self.current_account,
            "Full Name": acc["fullname"],
            "Balance": acc["balance"]
        }

    def deposit(self, amount):
        if self.current_account and amount > 0:
            self.accounts[self.current_account]["balance"] += amount
            self.save_data()
            return True
        return False

    def withdraw(self, amount):
        if self.current_account and 0 < amount <= self.accounts[self.current_account]["balance"]:
            self.accounts[self.current_account]["balance"] -= amount
            self.save_data()
            return True
        return False

    def logout(self):
        self.current_account = None

class BankApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.bank = BankSystem()

        self.title("Banking System")
        self.geometry("400x480")
        self.configure(bg="#e6f2ff")

        self.create_widgets()

    def create_widgets(self):
        self.header = tk.Label(self, text="Welcome to GIT Bank", font=("Arial", 20, "bold"), bg="#e6f2ff")
        self.header.pack(pady=20)

        # LOGIN FRAME
        self.login_frame = tk.Frame(self, bg="white", bd=2, relief=tk.RIDGE)
        self.login_frame.pack(padx=20, pady=10, fill=tk.X)

        tk.Label(self.login_frame, text="Account Number:", bg="white", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.login_acc_entry = tk.Entry(self.login_frame, font=("Arial", 12))
        self.login_acc_entry.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(self.login_frame, text="PIN:", bg="white", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.login_pin_entry = tk.Entry(self.login_frame, show="*", font=("Arial", 12))
        self.login_pin_entry.grid(row=1, column=1, padx=10, pady=10)

        self.login_btn = tk.Button(self.login_frame, text="Login", bg="#007acc", fg="white", font=("Arial", 12, "bold"), command=self.login)
        self.login_btn.grid(row=2, column=0, padx=10, pady=10, sticky="we")

        self.switch_to_create_btn = tk.Button(self.login_frame, text="Create Account", bg="#28a745", fg="white", font=("Arial", 12, "bold"), command=self.show_create_account)
        self.switch_to_create_btn.grid(row=2, column=1, padx=10, pady=10, sticky="we")

        self.login_frame.columnconfigure(0, weight=1)
        self.login_frame.columnconfigure(1, weight=1)

        # CREATE ACCOUNT FRAME
        self.create_frame = tk.Frame(self, bg="white", bd=2, relief=tk.RIDGE)

        tk.Label(self.create_frame, text="Full Name:", bg="white", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.create_fullname_entry = tk.Entry(self.create_frame, font=("Arial", 12))
        self.create_fullname_entry.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(self.create_frame, text="PIN (4 digits):", bg="white", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.create_pin_entry = tk.Entry(self.create_frame, show="*", font=("Arial", 12))
        self.create_pin_entry.grid(row=1, column=1, padx=10, pady=10)

        self.create_btn = tk.Button(self.create_frame, text="Create Account", bg="#28a745", fg="white", font=("Arial", 12, "bold"), command=self.create_account)
        self.create_btn.grid(row=2, column=0, padx=10, pady=10, sticky="we", columnspan=2)

        self.switch_to_login_btn = tk.Button(self.create_frame, text="Back to Login", bg="#6c757d", fg="white", font=("Arial", 12), command=self.show_login)
        self.switch_to_login_btn.grid(row=3, column=0, padx=10, pady=10, sticky="we", columnspan=2)

        self.create_frame.columnconfigure(0, weight=1)
        self.create_frame.columnconfigure(1, weight=1)

        # DASHBOARD FRAME
        self.dashboard_frame = tk.Frame(self, bg="white", bd=2, relief=tk.RIDGE)

        self.info_label = tk.Label(self.dashboard_frame, text="", font=("Arial", 14), bg="white", justify=tk.LEFT)
        self.info_label.pack(pady=15)

        tk.Label(self.dashboard_frame, text="Amount:", font=("Arial", 12), bg="white").pack(pady=5)
        self.amount_entry = tk.Entry(self.dashboard_frame, font=("Arial", 12))
        self.amount_entry.pack(pady=5)

        btn_frame = tk.Frame(self.dashboard_frame, bg="white")
        btn_frame.pack(pady=10)

        self.deposit_btn = tk.Button(btn_frame, text="Deposit", bg="#007acc", fg="white", font=("Arial", 12, "bold"), width=12, command=self.deposit)
        self.deposit_btn.pack(side=tk.LEFT, padx=10)

        self.withdraw_btn = tk.Button(btn_frame, text="Withdraw", bg="#dc3545", fg="white", font=("Arial", 12, "bold"), width=12, command=self.withdraw)
        self.withdraw_btn.pack(side=tk.LEFT, padx=10)

        self.logout_btn = tk.Button(self.dashboard_frame, text="Logout", bg="#6c757d", fg="white", font=("Arial", 12), command=self.logout)
        self.logout_btn.pack(pady=10)

    def show_create_account(self):
        self.login_frame.pack_forget()
        self.create_frame.pack(padx=20, pady=10, fill=tk.X)

    def show_login(self):
        self.create_frame.pack_forget()
        self.dashboard_frame.pack_forget()
        self.login_acc_entry.delete(0, tk.END)
        self.login_pin_entry.delete(0, tk.END)
        self.login_frame.pack(padx=20, pady=10, fill=tk.X)

    def login(self):
        acc_no = self.login_acc_entry.get().strip()
        pin = self.login_pin_entry.get().strip()

        if not acc_no or not pin:
            messagebox.showwarning("Input Error", "Please enter Account Number and PIN")
            return
        if self.bank.login(acc_no, pin):
            self.show_dashboard()
        else:
            messagebox.showerror("Login Failed", "Invalid Account Number or PIN.")

    def create_account(self):
        fullname = self.create_fullname_entry.get().strip()
        pin = self.create_pin_entry.get().strip()

        if not fullname or not pin:
            messagebox.showwarning("Input Error", "Please fill all fields")
            return

        if not pin.isdigit() or len(pin) != 4:
            messagebox.showwarning("Input Error", "PIN must be exactly 4 digits.")
            return

        acc_no = self.bank.create_account(fullname, pin)
        messagebox.showinfo("Account Created",
                            f"Account created successfully!\n\nAccount Number: {acc_no}\nPIN: {pin}\n\nPlease keep these details safe and login.")
        self.create_fullname_entry.delete(0, tk.END)
        self.create_pin_entry.delete(0, tk.END)
        self.show_login()

    def show_dashboard(self):
        self.login_frame.pack_forget()
        self.create_frame.pack_forget()
        self.dashboard_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        self.update_account_info()
        self.amount_entry.delete(0, tk.END)

    def update_account_info(self):
        info = self.bank.get_account_info()
        if info:
            info_text = (
                f"Account Number: {info['Account Number']}\n"
                f"Full Name: {info['Full Name']}\n"
                f"Balance: ${info['Balance']:.2f}"
            )
            self.info_label.config(text=info_text)

    def deposit(self):
        try:
            amount = float(self.amount_entry.get())
            if amount <= 0:
                raise ValueError
            if self.bank.deposit(amount):
                self.update_account_info()
                self.amount_entry.delete(0, tk.END)
                messagebox.showinfo("Deposit", f"${amount:.2f} deposited successfully.")
            else:
                messagebox.showerror("Error", "Deposit failed.")
        except ValueError:
            messagebox.showerror("Input Error", "Enter a valid positive amount.")

    def withdraw(self):
        try:
            amount = float(self.amount_entry.get())
            if amount <= 0:
                raise ValueError
            if self.bank.withdraw(amount):
                self.update_account_info()
                self.amount_entry.delete(0, tk.END)
                messagebox.showinfo("Withdraw", f"${amount:.2f} withdrawn successfully.")
            else:
                messagebox.showerror("Error", "Insufficient balance or invalid amount.")
        except ValueError:
            messagebox.showerror("Input Error", "Enter a valid positive amount.")

    def logout(self):
        self.bank.logout()
        self.dashboard_frame.pack_forget()
        self.show_login()
        messagebox.showinfo("Logout", "You have been logged out.")

if __name__ == "__main__":
    app = BankApp()
    app.mainloop()


