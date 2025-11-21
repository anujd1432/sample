import json
from tkinter import *
from tkinter import messagebox

database = "database.json"

def load_data():
    try:
        with open(database, "r") as f:
            return json.load(f)
    except:
        return []

def save_data(data):
    with open(database, "w") as f:
        json.dump(data, f, indent=4)

def update_details_window():
    update_win = Toplevel()
    update_win.title("Update Details")
    update_win.geometry("350x400")

    Label(update_win, text="Enter Account Number", font=("Arial", 12)).pack(pady=5)
    acc_entry = Entry(update_win)
    acc_entry.pack(pady=5)

    # Fields
    entries = {}
    fields = ["Name", "Phone", "Email", "Address", "Password"]

    for field in fields:
        Label(update_win, text=f"New {field}", font=("Arial", 11)).pack(pady=3)
        e = Entry(update_win)
        e.pack(pady=3)
        entries[field.lower()] = e

    def update_now():
        acc = acc_entry.get().strip()
        if not acc:
            messagebox.showerror("Error", "Enter account number!")
            return

        data = load_data()

        # Find account
        for user in data:
            if user["account_no"] == acc:

                # Update all fields
                user["name"] = entries["name"].get() or user["name"]
                user["phone"] = entries["phone"].get() or user["phone"]
                user["email"] = entries["email"].get() or user["email"]
                user["address"] = entries["address"].get() or user["address"]
                user["password"] = entries["password"].get() or user["password"]

                save_data(data)
                messagebox.showinfo("Success", "Details updated successfully!")
                update_win.destroy()
                return

        messagebox.showerror("Error", "Account not found!")

    Button(update_win, text="Update", font=("Arial", 12), command=update_now).pack(pady=15)