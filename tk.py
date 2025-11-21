# import tkinter as tk
# from tkinter import ttk, messagebox
# import json
# import random
# import string
# from pathlib import Path

# class BankApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Bank Management System")
#         self.root.geometry("600x500")
#         self.root.configure(bg="#f0f0f0")
#         self.root.resizable(False, False)

#         self.database = "database.json"
#         self.data = self.load_data()

#         # Title
#         title = tk.Label(root, text="Welcome to MyBank", font=("Helvetica", 20, "bold"), bg="#f0f0f0", fg="#2c3e50")
#         title.pack(pady=20)

#         # Buttons
#         style = ttk.Style()
#         style.configure("TButton", font=("Helvetica", 11), padding=10)

#         btn_frame = tk.Frame(root, bg="#f0f0f0")
#         btn_frame.pack(pady=20)

#         ttk.Button(btn_frame, text="1. Create Account", command=self.create_account_window).grid(row=0, column=0, padx=10, pady=8, sticky="ew")
#         ttk.Button(btn_frame, text="2. Deposit Money", command=self.deposit_window).grid(row=1, column=0, padx=10, pady=8, sticky="ew")
#         ttk.Button(btn_frame, text="3. Withdraw Money", command=self.withdraw_window).grid(row=2, column=0, padx=10, pady=8, sticky="ew")
#         ttk.Button(btn_frame, text="4. View Details", command=self.view_details_window).grid(row=3, column=0, padx=10, pady=8, sticky="ew")
#         ttk.Button(btn_frame, text="5. Update Details", command=self.update_details_window).grid(row=4, column=0, padx=10, pady=8, sticky="ew")
#         ttk.Button(btn_frame, text="6. Delete Account", command=self.delete_account_window).grid(row=5, column=0, padx=10, pady=8, sticky="ew")
#         ttk.Button(btn_frame, text="Exit", command=root.quit).grid(row=6, column=0, padx=10, pady=20, sticky="ew")

#         btn_frame.columnconfigure(0, weight=1)

#     def load_data(self):
#         if Path(self.database).exists():
#             try:
#                 with open(self.database, 'r') as f:
#                     return json.load(f)
#             except:
#                 return []
#         return []

#     def save_data(self):
#         with open(self.database, 'w') as f:
#             json.dump(self.data, f, indent=4)

#     def generate_account_no(self):
#         while True:
#             acc = ''.join(random.choices(string.ascii_uppercase, k=4)) + ''.join(random.choices(string.digits, k=6))
#             if not any(user['account no'] == acc for user in self.data):
#                 return acc

#     def find_account(self, acc_no, pin):
#         for user in self.data:
#             if user['account no'] == acc_no and user['pin'] == pin:
#                 return user
#         return None

#     # ==================== CREATE ACCOUNT ====================
#     def create_account_window(self):
#         win = tk.Toplevel(self.root)
#         win.title("Create Account")
#         win.geometry("400x500")
#         win.configure(bg="#ecf0f1")

#         tk.Label(win, text="Create New Account", font=("Helvetica", 16, "bold"), bg="#ecf0f1").pack(pady=15)

#         entries = {}
#         fields = ["Name", "Email", "Phone (10 digits)", "PIN (4 digits)"]
#         for field in fields:
#             tk.Label(win, text=field + ":", bg="#ecf0f1", font=("Helvetica", 10)).pack(anchor="w", padx=50)
#             entry = tk.Entry(win, width=30, font=("Helvetica", 11))
#             entry.pack(pady=5)
#             entries[field] = entry

#         def submit():
#             name = entries["Name"].get().strip()
#             email = entries["Email"].get().strip()
#             phone = entries["Phone (10 digits)"].get().strip()
#             pin = entries["PIN (4 digits)"].get().strip()

#             if not all([name, email, phone, pin]):
#                 messagebox.showerror("Error", "All fields are required!")
#                 return
#             if not phone.isdigit() or len(phone) != 10:
#                 messagebox.showerror("Error", "Phone must be 10 digits!")
#                 return
#             if not pin.isdigit() or len(pin) != 4:
#                 messagebox.showerror("Error", "PIN must be exactly 4 digits!")
#                 return

#             acc_no = self.generate_account_no()
#             account = {
#                 "name": name,
#                 "email": email,
#                 "phone no.": int(phone),
#                 "pin": int(pin),
#                 "account no": acc_no,
#                 "balance": 0
#             }
#             self.data.append(account)
#             self.save_data()
#             messagebox.showinfo("Success", f"Account Created!\nYour Account No: {acc_no}\nSave it securely!")
#             win.destroy()

#         tk.Button(win, text="Create Account", command=submit, bg="#27ae60", fg="white", font=("Helvetica", 11, "bold"), width=20).pack(pady=20)

#     # ==================== DEPOSIT ====================
#     def deposit_window(self):
#         win = tk.Toplevel(self.root)
#         win.title("Deposit Money")
#         win.geometry("400x300")
#         win.configure(bg="#ecf0f1")

#         tk.Label(win, text="Deposit Money", font=("Helvetica", 16, "bold"), bg="#ecf0f1").pack(pady=20)

#         acc_entry = tk.Entry(win, width=30)
#         pin_entry = tk.Entry(win, width=30, show="*")
#         amt_entry = tk.Entry(win, width=30)

#         tk.Label(win, text="Account No:", bg="#ecf0f1").pack()
#         acc_entry.pack(pady=5)
#         tk.Label(win, text="PIN:", bg="#ecf0f1").pack()
#         pin_entry.pack(pady=5)
#         tk.Label(win, text="Amount:", bg="#ecf0f1").pack()
#         amt_entry.pack(pady=5)

#         def deposit():
#             acc_no = acc_entry.get()
#             pin = pin_entry.get()
#             if not pin.isdigit() or len(pin) != 4:
#                 messagebox.showerror("Error", "Invalid PIN!")
#                 return
#             try:
#                 amount = float(amt_entry.get())
#                 if amount <= 0:
#                     raise ValueError
#             except:
#                 messagebox.showerror("Error", "Enter valid amount!")
#                 return

#             user = self.find_account(acc_no, int(pin))
#             if not user:
#                 messagebox.showerror("Error", "Invalid Account No or PIN!")
#             else:
#                 user['balance'] += amount
#                 self.save_data()
#                 messagebox.showinfo("Success", f"₹{amount} Deposited!\nNew Balance: ₹{user['balance']}")
#                 win.destroy()

#         tk.Button(win, text="Deposit", command=deposit, bg="#27ae60", fg="white", font=("Helvetica", 11, "bold")).pack(pady=20)

#     # ==================== WITHDRAW ====================
#     def withdraw_window(self):
#         win = tk.Toplevel(self.root)
#         win.title("Withdraw Money")
#         win.geometry("400x300")
#         win.configure(bg="#ecf0f1")

#         tk.Label(win, text="Withdraw Money", font=("Helvetica", 16, "bold"), bg="#ecf0f1").pack(pady=20)

#         acc_entry = tk.Entry(win, width=30)
#         pin_entry = tk.Entry(win, width=30, show="*")
#         amt_entry = tk.Entry(win, width=30)

#         tk.Label(win, text="Account No:", bg="#ecf0f1").pack()
#         acc_entry.pack(pady=5)
#         tk.Label(win, text="PIN:", bg="#ecf0f1").pack()
#         pin_entry.pack(pady=5)
#         tk.Label(win, text="Amount:", bg="#ecf0f1").pack()
#         amt_entry.pack(pady=5)

#         def withdraw():
#             acc_no = acc_entry.get()
#             pin = pin_entry.get()
#             if not pin.isdigit() or len(pin) != 4:
#                 messagebox.showerror("Error", "Invalid PIN!")
#                 return
#             try:
#                 amount = float(amt_entry.get())
#                 if amount <= 0:
#                     raise ValueError
#             except:
#                 messagebox.showerror("Error", "Enter valid amount!")
#                 return

#             user = self.find_account(acc_no, int(pin))
#             if not user:
#                 messagebox.showerror("Error", "Invalid Account No or PIN!")
#             elif user['balance'] < amount:
#                 messagebox.showerror("Error", "Insufficient Balance!")
#             else:
#                 user['balance'] -= amount
#                 self.save_data()
#                 messagebox.showinfo("Success", f"₹{amount} Withdrawn!\nRemaining Balance: ₹{user['balance']}")
#                 win.destroy()

#         tk.Button(win, text="Withdraw", command=withdraw, bg="#e74c3c", fg="white", font=("Helvetica", 11, "bold")).pack(pady=20)

#     # ==================== VIEW DETAILS ====================
#     def view_details_window(self):
#         win = tk.Toplevel(self.root)
#         win.title("Account Details")
#         win.geometry("400x400")
#         win.configure(bg="#ecf0f1")

#         tk.Label(win, text="Enter Credentials", font=("Helvetica", 14), bg="#ecf0f1").pack(pady=20)

#         acc_entry = tk.Entry(win, width=30)
#         pin_entry = tk.Entry(win, width=30, show="*")
#         tk.Label(win, text="Account No:").pack()
#         acc_entry.pack(pady=5)
#         tk.Label(win, text="PIN:").pack()
#         pin_entry.pack(pady=5)

#         result_label = tk.Label(win, text="", font=("Courier", 11), bg="#ecf0f1", justify="left")
#         result_label.pack(pady=20)

#         def show():
#             acc_no = acc_entry.get()
#             pin = pin_entry.get()
#             if not pin.isdigit() or len(pin) != 4:
#                 messagebox.showerror("Error", "Invalid PIN!")
#                 return
#             user = self.find_account(acc_no, int(pin))
#             if not user:
#                 result_label.config(text="Invalid Credentials!", fg="red")
#             else:
#                 info = f"""
# Name         : {user['name']}
# Email        : {user['email']}
# Phone        : {user['phone no.']}
# Account No   : {user['account no']}
# Balance      : ₹{user['balance']}
#                 """
#                 result_label.config(text=info.strip(), fg="green")

#         tk.Button(win, text="Show Details", command=show, bg="#3498db", fg="white").pack(pady=10)

#     # ==================== UPDATE & DELETE (Simple versions) ====================
#     def update_details_window(self):
#         messagebox.showinfo("Update", "Update feature coming soon in next version!")

#     def delete_account_window(self):
#         if messagebox.askyesno("Delete Account", "This will permanently delete your account.\nAre you sure?"):
#             messagebox.showinfo("Deleted", "Account deletion coming soon!")

# # ================ Run the App ================
# if __name__ == "__main__":
#     root = tk.Tk()
#     app = BankApp(root)
#     root.mainloop()

# import tkinter as tk
# from tkinter import ttk, messagebox
# import json
# import random
# import string
# from pathlib import Path

# class BankApp:
#     def __init__(self, root):   # ← FIXED CONSTRUCTOR
#         self.root = root
#         self.root.title("Bank Management System")
#         self.root.geometry("600x500")
#         self.root.configure(bg="#f0f0f0")
#         self.root.resizable(False, False)

#         self.database = "database.json"
#         self.data = self.load_data()

#         title = tk.Label(root, text="Welcome to MyBank", font=("Helvetica", 20, "bold"),
#                          bg="#f0f0f0", fg="#2c3e50")
#         title.pack(pady=20)

#         style = ttk.Style()
#         style.configure("TButton", font=("Helvetica", 11), padding=10)

#         btn_frame = tk.Frame(root, bg="#f0f0f0")
#         btn_frame.pack(pady=20)

#         ttk.Button(btn_frame, text="1. Create Account", command=self.create_account_window).grid(row=0, column=0, padx=10, pady=8, sticky="ew")
#         ttk.Button(btn_frame, text="2. Deposit Money", command=self.deposit_window).grid(row=1, column=0, padx=10, pady=8, sticky="ew")
#         ttk.Button(btn_frame, text="3. Withdraw Money", command=self.withdraw_window).grid(row=2, column=0, padx=10, pady=8, sticky="ew")
#         ttk.Button(btn_frame, text="4. View Details", command=self.view_details_window).grid(row=3, column=0, padx=10, pady=8, sticky="ew")
#         ttk.Button(btn_frame, text="5. Update Details", command=self.update_details_window).grid(row=4, column=0, padx=10, pady=8, sticky="ew")
#         ttk.Button(btn_frame, text="6. Delete Account", command=self.delete_account_window).grid(row=5, column=0, padx=10, pady=8, sticky="ew")
#         ttk.Button(btn_frame, text="Exit", command=root.quit).grid(row=6, column=0, padx=10, pady=20, sticky="ew")

#         btn_frame.columnconfigure(0, weight=1)

#     def load_data(self):
#         if Path(self.database).exists():
#             try:
#                 with open(self.database, 'r') as f:
#                     return json.load(f)
#             except json.JSONDecodeError:
#                 return []
#         return []

#     def save_data(self):
#         with open(self.database, 'w') as f:
#             json.dump(self.data, f, indent=4)

#     def generate_account_no(self):
#         while True:
#             acc = ''.join(random.choices(string.ascii_uppercase, k=4)) + ''.join(random.choices(string.digits, k=6))
#             if not any(user['account no'] == acc for user in self.data):
#                 return acc

#     def find_account(self, acc_no, pin):
#         for user in self.data:
#             if user['account no'] == acc_no and user['pin'] == pin:
#                 return user
#         return None

#     # ==================== CREATE ====================
#     def create_account_window(self):
#         win = tk.Toplevel(self.root)
#         win.title("Create Account")
#         win.geometry("400x500")
#         win.configure(bg="#ecf0f1")

#         tk.Label(win, text="Create New Account", font=("Helvetica", 16, "bold"), bg="#ecf0f1").pack(pady=15)

#         entries = {}
#         fields = ["Name", "Email", "Phone (10 digits)", "PIN (4 digits)"]
#         for field in fields:
#             tk.Label(win, text=field + ":", bg="#ecf0f1", font=("Helvetica", 10)).pack(anchor="w", padx=50)
#             entry = tk.Entry(win, width=30, font=("Helvetica", 11))
#             entry.pack(pady=5)
#             entries[field] = entry

#         def submit():
#             name = entries["Name"].get().strip()
#             email = entries["Email"].get().strip()
#             phone = entries["Phone (10 digits)"].get().strip()
#             pin = entries["PIN (4 digits)"].get().strip()

#             if not all([name, email, phone, pin]):
#                 messagebox.showerror("Error", "All fields are required!")
#                 return
#             if not phone.isdigit() or len(phone) != 10:
#                 messagebox.showerror("Error", "Phone must be 10 digits!")
#                 return
#             if not pin.isdigit() or len(pin) != 4:
#                 messagebox.showerror("Error", "PIN must be exactly 4 digits!")
#                 return

#             acc_no = self.generate_account_no()
#             account = {
#                 "name": name,
#                 "email": email,
#                 "phone no.": int(phone),
#                 "pin": int(pin),
#                 "account no": acc_no,
#                 "balance": 0
#             }
#             self.data.append(account)
#             self.save_data()
#             messagebox.showinfo("Success", f"Account Created!\nYour Account No: {acc_no}")
#             win.destroy()

#         tk.Button(win, text="Create Account", command=submit, bg="#27ae60",
#                   fg="white", font=("Helvetica", 11, "bold"), width=20).pack(pady=20)

#     # ==================== DEPOSIT ====================
#     def deposit_window(self):
#         win = tk.Toplevel(self.root)
#         win.title("Deposit Money")
#         win.geometry("400x300")
#         win.configure(bg="#ecf0f1")

#         tk.Label(win, text="Deposit Money", font=("Helvetica", 16, "bold"), bg="#ecf0f1").pack(pady=20)

#         acc_entry = tk.Entry(win, width=30)
#         pin_entry = tk.Entry(win, width=30, show="*")
#         amt_entry = tk.Entry(win, width=30)

#         tk.Label(win, text="Account No:", bg="#ecf0f1").pack()
#         acc_entry.pack(pady=5)
#         tk.Label(win, text="PIN:", bg="#ecf0f1").pack()
#         pin_entry.pack(pady=5)
#         tk.Label(win, text="Amount:", bg="#ecf0f1").pack()
#         amt_entry.pack(pady=5)

#         def deposit():
#             acc_no = acc_entry.get()
#             pin = pin_entry.get()
#             if not pin.isdigit() or len(pin) != 4:
#                 messagebox.showerror("Error", "Invalid PIN!")
#                 return
#             try:
#                 amount = float(amt_entry.get())
#                 if amount <= 0:
#                     raise ValueError
#             except:
#                 messagebox.showerror("Error", "Enter valid amount!")
#                 return

#             user = self.find_account(acc_no, int(pin))
#             if not user:
#                 messagebox.showerror("Error", "Invalid Account No or PIN!")
#             else:
#                 user['balance'] += amount
#                 self.save_data()
#                 messagebox.showinfo("Success", f"₹{amount} Deposited!\nNew Balance: ₹{user['balance']}")
#                 win.destroy()

#         tk.Button(win, text="Deposit", command=deposit, bg="#27ae60",
#                   fg="white", font=("Helvetica", 11, "bold")).pack(pady=20)

#     # ==================== WITHDRAW ====================
#     def withdraw_window(self):
#         win = tk.Toplevel(self.root)
#         win.title("Withdraw Money")
#         win.geometry("400x300")
#         win.configure(bg="#ecf0f1")

#         tk.Label(win, text="Withdraw Money", font=("Helvetica", 16, "bold"), bg="#ecf0f1").pack(pady=20)

#         acc_entry = tk.Entry(win, width=30)
#         pin_entry = tk.Entry(win, width=30, show="*")
#         amt_entry = tk.Entry(win, width=30)

#         tk.Label(win, text="Account No:", bg="#ecf0f1").pack()
#         acc_entry.pack(pady=5)
#         tk.Label(win, text="PIN:", bg="#ecf0f1").pack()
#         pin_entry.pack(pady=5)
#         tk.Label(win, text="Amount:", bg="#ecf0f1").pack()
#         amt_entry.pack(pady=5)

#         def withdraw():
#             acc_no = acc_entry.get()
#             pin = pin_entry.get()
#             if not pin.isdigit() or len(pin) != 4:
#                 messagebox.showerror("Error", "Invalid PIN!")
#                 return
#             try:
#                 amount = float(amt_entry.get())
#                 if amount <= 0:
#                     raise ValueError
#             except:
#                 messagebox.showerror("Error", "Enter valid amount!")
#                 return

#             user = self.find_account(acc_no, int(pin))
#             if not user:
#                 messagebox.showerror("Error", "Invalid Account No or PIN!")
#             elif user['balance'] < amount:
#                 messagebox.showerror("Error", "Insufficient Balance!")
#             else:
#                 user['balance'] -= amount
#                 self.save_data()
#                 messagebox.showinfo("Success", f"₹{amount} Withdrawn!\nRemaining Balance: ₹{user['balance']}")
#                 win.destroy()

#         tk.Button(win, text="Withdraw", command=withdraw, bg="#e74c3c",
#                   fg="white", font=("Helvetica", 11, "bold")).pack(pady=20)

#     # ==================== VIEW DETAILS ====================
#     def view_details_window(self):
#         win = tk.Toplevel(self.root)
#         win.title("Account Details")
#         win.geometry("400x400")
#         win.configure(bg="#ecf0f1")

#         tk.Label(win, text="Enter Credentials", font=("Helvetica", 14),
#                  bg="#ecf0f1").pack(pady=20)

#         acc_entry = tk.Entry(win, width=30)
#         pin_entry = tk.Entry(win, width=30, show="*")

#         tk.Label(win, text="Account No:").pack()
#         acc_entry.pack(pady=5)
#         tk.Label(win, text="PIN:").pack()
#         pin_entry.pack(pady=5)

#         result_label = tk.Label(win, text="", font=("Courier", 11),
#                                 bg="#ecf0f1", justify="left")
#         result_label.pack(pady=20)

#         def show():
#             acc_no = acc_entry.get()
#             pin = pin_entry.get()
#             if not pin.isdigit() or len(pin) != 4:
#                 messagebox.showerror("Error", "Invalid PIN!")
#                 return
#             user = self.find_account(acc_no, int(pin))
#             if not user:
#                 result_label.config(text="Invalid Credentials!", fg="red")
#             else:
#                 info = f"""
# Name         : {user['name']}
# Email        : {user['email']}
# Phone        : {user['phone no.']}
# Account No   : {user['account no']}
# Balance      : ₹{user['balance']}
#                 """
#                 result_label.config(text=info.strip(), fg="green")

#         tk.Button(win, text="Show Details", command=show, bg="#3498db",
#                   fg="white").pack(pady=10)

#     # ==================== UPDATE DETAILS ====================
#     def update_details_window(self):
#         win = tk.Toplevel(self.root)
#         win.title("Update Account")
#         win.geometry("400x300")
#         win.configure(bg="#ecf0f1")

#         tk.Label(win, text="Verify Your Account", font=("Helvetica", 14, "bold"),
#                  bg="#ecf0f1").pack(pady=20)

#         acc = tk.Entry(win, width=30)
#         pin = tk.Entry(win, width=30, show="*")

#         tk.Label(win, text="Account No:").pack()
#         acc.pack(pady=5)
#         tk.Label(win, text="Current PIN:").pack()
#         pin.pack(pady=5)

#         def verify():
#             a = acc.get().strip()
#             p = pin.get().strip()

#             if not p.isdigit() or len(p) != 4:
#                 messagebox.showerror("Error", "Invalid PIN!")
#                 return

#             user = self.find_account(a, int(p))
#             if not user:
#                 messagebox.showerror("Error", "Invalid Account or PIN!")
#                 return

#             win.destroy()
#             self.open_edit_window(user)

#         tk.Button(win, text="Verify", command=verify, bg="#3498db",
#                   fg="white", font=("Helvetica", 11, "bold")).pack(pady=20)

#     def open_edit_window(self, user):
#         w = tk.Toplevel(self.root)
#         w.title("Edit Details")
#         w.geometry("400x600")
#         w.configure(bg="#ecf0f1")

#         tk.Label(w, text="Update Your Details", font=("Helvetica", 16, "bold"),
#                  bg="#ecf0f1").pack(pady=20)

#         fields = {
#             "Name": tk.Entry(w, width=30),
#             "Email": tk.Entry(w, width=30),
#             "Phone (10 digits)": tk.Entry(w, width=30),
#             "New PIN (4 digits)": tk.Entry(w, width=30, show="*")
#         }

#         fields["Name"].insert(0, user["name"])
#         fields["Email"].insert(0, user["email"])
#         fields["Phone (10 digits)"].insert(0, user["phone no."])
#         fields["New PIN (4 digits)"].insert(0, user["pin"])

#         for label_text, entry in fields.items():
#             tk.Label(w, text=label_text + ":", bg="#ecf0f1").pack(anchor="w", padx=50)
#             entry.pack(pady=5)

#         def update_now():
#             n = fields["Name"].get().strip()
#             e = fields["Email"].get().strip()
#             ph = fields["Phone (10 digits)"].get().strip()
#             p = fields["New PIN (4 digits)"].get().strip()

#             if not all([n, e, ph, p]):
#                 messagebox.showerror("Error", "All fields required!")
#                 return
#             if not ph.isdigit() or len(ph) != 10:
#                 messagebox.showerror("Error", "Phone must be 10 digits!")
#                 return
#             if not p.isdigit() or len(p) != 4:
#                 messagebox.showerror("Error", "PIN must be 4 digits!")
#                 return

#             user["name"] = n
#             user["email"] = e
#             user["phone no."] = int(ph)
#             user["pin"] = int(p)

#             self.save_data()
#             messagebox.showinfo("Success", "Details Updated Successfully!")
#             w.destroy()

#         tk.Button(w, text="Save Changes", command=update_now, bg="#27ae60",
#                   fg="white", font=("Helvetica", 11, "bold")).pack(pady=20)

#     # ==================== DELETE ACCOUNT ====================
#     def delete_account_window(self):
#         win = tk.Toplevel(self.root)
#         win.title("Delete Account")
#         win.geometry("350x250")
#         win.configure(bg="#ecf0f1")

#         tk.Label(win, text="Delete Account", font=("Helvetica", 16, "bold"),
#                  bg="#ecf0f1").pack(pady=20)

#         acc = tk.Entry(win, width=30)
#         pin = tk.Entry(win, width=30, show="*")

#         tk.Label(win, text="Account No:").pack()
#         acc.pack(pady=5)
#         tk.Label(win, text="PIN:").pack()
#         pin.pack(pady=5)

#         def delete():
#             a = acc.get().strip()
#             p = pin.get().strip()

#             if not p.isdigit() or len(p) != 4:
#                 messagebox.showerror("Error", "Invalid PIN!")
#                 return

#             user = self.find_account(a, int(p))
#             if not user:
#                 messagebox.showerror("Error", "Account not found!")
#                 return

#             if messagebox.askyesno("Confirm", "Are you sure you want to delete this account?"):
#                 self.data.remove(user)
#                 self.save_data()
#                 messagebox.showinfo("Deleted", "Account deleted successfully!")
#                 win.destroy()

#         tk.Button(win, text="Delete Account", command=delete, bg="#e74c3c",
#                   fg="white", font=("Helvetica", 11, "bold")).pack(pady=20)

# # ==================== RUN APP ====================
# if __name__ == "__main__":   # ← FIXED MAIN CHECK
#     root = tk.Tk()
#     app = BankApp(root)
#     root.mainloop()
