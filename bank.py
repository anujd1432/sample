import streamlit as st
import json
import random
import string
from pathlib import Path

# ========================= CONFIG =========================
st.set_page_config(
    page_title="MyBank - Digital Banking",
    page_icon="bank",
    layout="centered"
)

# ========================= DATABASE =========================
DATABASE = "database.json"

def load_data():
    if Path(DATABASE).exists():
        with open(DATABASE, "r") as f:
            return json.load(f)
    return []

def save_data(data):
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)

def generate_account_no():
    while True:
        acc = "MYB" + ''.join(random.choices(string.digits, k=7))
        if not any(user["account no"] == acc for user in data):
            return acc

# Load data
data = load_data()

# ========================= APP =========================
st.title("MyBank - Your Digital Bank")
st.markdown("### Secure • Simple • Fast")

menu = ["Home", "Create Account", "Deposit", "Withdraw", "View Details", "Update Profile", "Delete Account"]
choice = st.sidebar.selectbox("Menu", menu)

# ========================= HOME =========================
if choice == "Home":
    st.image("https://img.freepik.com/free-vector/online-banking-technology-isometric_1284-53709.jpg?w=826", use_column_width=True)
    st.markdown("""
    Welcome to **MyBank** – A simple and secure banking system built with ❤️ using Streamlit.
    
    Use the sidebar to navigate and manage your account.
    """)

# ========================= CREATE ACCOUNT =========================
elif choice == "Create Account":
    st.subheader("Create New Account")
    with st.form("create_account"):
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        phone = st.text_input("Phone Number (10 digits)")
        pin = st.text_input("Set 4-Digit PIN", type="password", max_chars=4)

        submitted = st.form_submit_button("Create Account")
        if submitted:
            if not all([name, email, phone, pin]):
                st.error("All fields are required!")
            elif not phone.isdigit() or len(phone) != 10:
                st.error("Phone must be 10 digits!")
            elif not pin.isdigit() or len(pin) != 4:
                st.error("PIN must be exactly 4 digits!")
            else:
                acc_no = generate_account_no()
                new_user = {
                    "name": name,
                    "email": email,
                    "phone no.": int(phone),
                    "pin": int(pin),
                    "account no": acc_no,
                    "balance": 0.0
                }
                data.append(new_user)
                save_data(data)
                st.success(f"Account Created Successfully!")
                st.balloons()
                st.info(f"Your Account Number: **{acc_no}**")
                st.warning("Save your Account Number & PIN securely. You won't see them again!")

# ========================= DEPOSIT =========================
elif choice == "Deposit":
    st.subheader("Deposit Money")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password", max_chars=4)
    amount = st.number_input("Amount to Deposit (₹)", min_value=1.0, step=100.0)

    if st.button("Deposit"):
        if not pin.isdigit() or len(pin) != 4:
            st.error("Invalid PIN!")
        else:
            user = next((u for u in data if u["account no"] == acc_no and u["pin"] == int(pin)), None)
            if user:
                user["balance"] += float(amount)
                save_data(data)
                st.success(f"₹{amount} deposited successfully!")
                st.info(f"New Balance: ₹{user['balance']}")
                st.balloons()
            else:
                st.error("Invalid Account Number or PIN!")

# ========================= WITHDRAW =========================
elif choice == "Withdraw":
    st.subheader("Withdraw Money")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password", max_chars=4)
    amount = st.number_input("Amount to Withdraw (₹)", min_value=1.0, step=100.0)

    if st.button("Withdraw"):
        if not pin.isdigit() or len(pin) != 4:
            st.error("Invalid PIN!")
        else:
            user = next((u for u in data if u["account no"] == acc_no and u["pin"] == int(pin)), None)
            if not user:
                st.error("Invalid Account Number or PIN!")
            elif user["balance"] < amount:
                st.error("Insufficient Balance!")
            else:
                user["balance"] -= float(amount)
                save_data(data)
                st.success(f"₹{amount} withdrawn successfully!")
                st.info(f"Remaining Balance: ₹{user['balance']}")
                st.success("Take your cash!")

# ========================= VIEW DETAILS =========================
elif choice == "View Details":
    st.subheader("Account Details")
    acc_no = st.text_input("Enter Account Number")
    pin = st.text_input("Enter PIN", type="password", max_chars=4)

    if st.button("Show Details"):
        if not pin.isdigit() or len(pin) != 4:
            st.error("Invalid PIN!")
        else:
            user = next((u for u in data if u["account no"] == acc_no and u["pin"] == int(pin)), None)
            if user:
                st.success("Account Found!")
                st.write(f"**Name:** {user['name']}")
                st.write(f"**Email:** {user['email']}")
                st.write(f"**Phone:** {user['phone no.']}")
                st.write(f"**Account No:** {user['account no']}")
                st.write(f"**Balance:** ₹{user['balance']}")
            else:
                st.error("Invalid Account Number or PIN!")

# ========================= UPDATE PROFILE =========================
elif choice == "Update Profile":
    st.subheader("Update Profile")

    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password", max_chars=4)

    if st.button("Verify Account"):
        if not pin.isdigit() or len(pin) != 4:
            st.error("Invalid PIN!")
        else:
            user = next((u for u in data if u["account no"] == acc_no and u["pin"] == int(pin)), None)

            if user:
                st.success("Account Verified!")

                with st.form("update_form"):
                    new_name = st.text_input("New Name", value=user["name"])
                    new_email = st.text_input("New Email", value=user["email"])
                    new_phone = st.text_input("New Phone", value=str(user["phone no."]))
                    new_pin = st.text_input("New PIN (optional)", type="password", max_chars=4)

                    if st.form_submit_button("Update"):
                        user["name"] = new_name
                        user["email"] = new_email

                        if new_phone.isdigit() and len(new_phone) == 10:
                            user["phone no."] = int(new_phone)

                        if new_pin:
                            user["pin"] = int(new_pin)

                        save_data(data)
                        st.success("Profile Updated Successfully!")
                        st.balloons()
            else:
                st.error("Invalid Account Number or PIN!")

# ========================= DELETE ACCOUNT =========================
elif choice == "Delete Account":
    st.subheader("Delete Account")
    st.warning("This action is permanent!")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password", max_chars=4)

    if st.button("Delete Account Permanently"):
        if not pin.isdigit() or len(pin) != 4:
            st.error("Invalid PIN!")
        else:
            user = next((u for u in data if u["account no"] == acc_no and u["pin"] == int(pin)), None)
            if user:
                data.remove(user)
                save_data(data)
                st.error("Account Deleted Permanently!")
                st.info("Thank you for banking with us.")
            else:
                st.error("Invalid credentials!")

# ========================= FOOTER =========================
st.markdown("---")
st.markdown("<small>Made with ❤️ using Streamlit • Data stored locally in database.json</small>", unsafe_allow_html=True)