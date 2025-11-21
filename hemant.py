import streamlit as st
import json
from pathlib import Path
import random
import string

# --- Configuration ---
DATABASE_FILE = 'database.json'

# --- Utility Functions for Data Handling ---

def load_data():
    """Loads all bank account data from the JSON file."""
    try:
        if Path(DATABASE_FILE).exists():
            with open(DATABASE_FILE, 'r') as f:
                return json.loads(f.read())
        else:
            return []
    except Exception as err:
        st.error(f"An error occurred while loading data: {err}")
        return []

def update_data(data):
    """Writes the current bank account data to the JSON file."""
    try:
        with open(DATABASE_FILE, 'w') as f:
            f.write(json.dumps(data, indent=4))
        return True
    except Exception as err:
        st.error(f"An error occurred while saving data: {err}")
        return False

def generate_account_no():
    """Generates a random 9-character account number (5 letters, 4 digits)."""
    alpha = random.choices(string.ascii_letters, k=5)
    digits = random.choices(string.digits, k=4)
    id_list = alpha + digits
    random.shuffle(id_list)
    return "".join(id_list)

# --- Core Bank Logic Functions ---

def create_account(name, email, phone_no, pin):
    """Handles the creation of a new bank account."""
    data = load_data()
    
    # Input Validation
    if len(str(pin)) != 4:
        st.error("❌ Pin must be exactly 4 digits.")
        return
    if len(str(phone_no)) != 10:
        st.error("❌ Phone Number must be exactly 10 digits.")
        return
    
    # Check if phone number is already registered (optional, but good practice)
    if any(acc['phone No.'] == phone_no for acc in data):
        st.error("❌ An account with this phone number already exists.")
        return

    # Create new account
    d = {
        "name": name,
        "email": email,
        "phone No.": phone_no,
        "pin": pin,
        "AccountNo": generate_account_no(),
        'balance': 0
    }
    
    data.append(d)
    if update_data(data):
        st.success("✅ Account created successfully!")
        st.info(f"*Please note down your Account Number:* {d['AccountNo']}")

def find_user(acc_no, pin):
    """Helper function to find a user by account number and pin."""
    data = load_data()
    # Note: Pin is converted to int during account creation, so compare as int
    return next((i for i in data if i['AccountNo'] == acc_no and i['pin'] == int(pin)), None)

def deposit_money(acc_no, pin, amount):
    """Handles depositing money into an account."""
    data = load_data()
    
    try:
        user_index = next(i for i, acc in enumerate(data) if acc['AccountNo'] == acc_no and acc['pin'] == int(pin))
        user_data = data[user_index]
    except StopIteration:
        st.error("❌ User data not found. Check Account Number and Pin.")
        return

    if amount <= 0:
        st.error("❌ Invalid amount.")
        return
    if amount > 10000:
        st.error("❌ Deposit limit exceeded (max ₹10,000 per transaction).")
        return

    user_data['balance'] += amount
    if update_data(data):
        st.success(f"✅ Amount *₹{amount}* deposited successfully!")
        st.markdown(f"*New Balance:* *₹{user_data['balance']}*")

def withdraw_money(acc_no, pin, amount):
    """Handles withdrawing money from an account."""
    data = load_data()

    try:
        user_index = next(i for i, acc in enumerate(data) if acc['AccountNo'] == acc_no and acc['pin'] == int(pin))
        user_data = data[user_index]
    except StopIteration:
        st.error("❌ User data not found. Check Account Number and Pin.")
        return
    
    if amount <= 0:
        st.error("❌ Invalid amount.")
        return
    if amount > 10000:
        st.error("❌ Withdrawal limit exceeded (max ₹10,000 per transaction).")
        return
    
    if user_data['balance'] < amount:
        st.error("❌ Insufficient Balance.")
        return

    user_data['balance'] -= amount
    if update_data(data):
        st.success(f"✅ Amount *₹{amount}* withdrawn successfully!")
        st.markdown(f"*New Balance:* *₹{user_data['balance']}*")

def update_details_logic(acc_no, pin, new_name, new_email, new_phone_no, new_pin):
    """Handles updating account details."""
    data = load_data()
    
    try:
        user_index = next(i for i, acc in enumerate(data) if acc['AccountNo'] == acc_no and acc['pin'] == int(pin))
        user_data = data[user_index]
    except StopIteration:
        st.error("❌ User not found. Check Account Number and Pin.")
        return

    # Prepare update dictionary, defaulting to existing values if new input is empty
    updates = {}
    updates['name'] = new_name if new_name else user_data['name']
    updates['email'] = new_email if new_email else user_data['email']

    # Handle phone number and pin, performing validation if they are changed
    
    # Phone No.
    updated_phone = new_phone_no if new_phone_no else str(user_data['phone No.'])
    if len(updated_phone) != 10 or not updated_phone.isdigit():
         st.error("❌ Updated Phone Number must be exactly 10 digits.")
         return
    updates['phone No.'] = int(updated_phone)

    # Pin
    updated_pin = new_pin if new_pin else str(user_data['pin'])
    if len(updated_pin) != 4 or not updated_pin.isdigit():
        st.error("❌ Updated Pin must be exactly 4 digits.")
        return
    updates['pin'] = int(updated_pin)
    
    # Apply updates
    data[user_index].update(updates)
    
    if update_data(data):
        st.success("✅ Data Updated Successfully!")
        
def delete_account_logic(acc_no, pin):
    """Handles deleting an account."""
    data = load_data()
    
    try:
        # Find index to delete
        user_index = next(i for i, acc in enumerate(data) if acc['AccountNo'] == acc_no and acc['pin'] == int(pin))
        
        # Remove the account dictionary
        del data[user_index]
        
        if update_data(data):
            st.session_state.logged_in = False # Log out the user
            st.session_state.menu = "Home"
            st.success("✅ Account deleted successfully.")
            st.rerun()
            
    except StopIteration:
        st.error("❌ User not found. Check Account Number and Pin.")
    except Exception as e:
        st.error(f"❌ An error occurred during deletion: {e}")

# --- Streamlit Interface Functions ---

def render_home():
    """Renders the main application screen."""
    st.title("🏦 Simple Banking System")
    st.image("https://images.unsplash.com/photo-1620288869150-13be9a241f89?q=80&w=2940&auto=format&fit=crop&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D", width=600)
    st.markdown("""
        Welcome to the Simple Banking System! Use the sidebar to navigate the following actions:
        * *Create Account:* Get a new account number.
        * *Login:* Access your account for transactions.
    """)

def render_create_account():
    """Renders the account creation form."""
    st.header("📝 Create New Account")
    
    with st.form("create_account_form"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        # Use st.text_input for phone and pin to allow non-numeric checks 
        # (like checking length before converting to int)
        phone_no_str = st.text_input("Phone Number (10 digits only)")
        pin_str = st.text_input("Pin (4 digits only)", type="password")
        
        submitted = st.form_submit_button("Submit")
        
        if submitted:
            # Basic non-empty checks
            if not all([name, email, phone_no_str, pin_str]):
                st.error("❌ Please fill in all fields.")
            # Numeric/Length checks
            elif not phone_no_str.isdigit() or not pin_str.isdigit():
                 st.error("❌ Phone No. and Pin must contain only digits.")
            elif len(phone_no_str) != 10 or len(pin_str) != 4:
                # The create_account function will handle the specific length errors
                create_account(name, email, int(phone_no_str), int(pin_str))
            else:
                 create_account(name, email, int(phone_no_str), int(pin_str))

def render_login():
    """Renders the login form."""
    st.sidebar.header("🔑 Account Login")

    # Use a small form for login to isolate the input submission
    with st.sidebar.form("login_form"):
        acc_no = st.text_input("Account Number")
        pin = st.text_input("Pin", type="password")
        
        login_submitted = st.form_submit_button("Login")

        if login_submitted:
            if not acc_no or not pin:
                st.sidebar.error("Please enter Account No. and Pin.")
                return

            user = find_user(acc_no, pin)
            
            if user:
                # Store login details in session state
                st.session_state.logged_in = True
                st.session_state.acc_no = acc_no
                st.session_state.pin = pin
                st.sidebar.success(f"Welcome, {user['name']}!")
                st.rerun() # Re-run to update the sidebar menu
            else:
                st.sidebar.error("Invalid Account Number or Pin.")

def render_transaction_menu(user_data):
    """Renders the main menu for logged-in users."""
    st.sidebar.header("Account Actions")
    st.sidebar.markdown(f"*Hello, {user_data['name']}!*")
    st.sidebar.markdown(f"*Balance:* ₹{user_data['balance']}")
    
    # Radio buttons for selecting action
    action = st.sidebar.radio("Select Action:", 
        ("Deposit Money", "Withdraw Money", "Show Details", "Update Details", "Delete Account"),
        key='transaction_action')

    # Assign selected action to the main menu
    st.session_state.menu = action

def render_deposit():
    """Renders the deposit money form."""
    st.header("💰 Deposit Money")
    
    with st.form("deposit_form"):
        amount = st.number_input("Enter Amount to Deposit (Max ₹10000)", min_value=1, step=100)
        submitted = st.form_submit_button("Deposit")
        
        if submitted:
            # Deposit function uses session state account/pin
            deposit_money(st.session_state.acc_no, st.session_state.pin, int(amount))

def render_withdraw():
    """Renders the withdraw money form."""
    st.header("💸 Withdraw Money")
    
    with st.form("withdraw_form"):
        amount = st.number_input("Enter Amount to Withdraw (Max ₹10000)", min_value=1, step=100)
        submitted = st.form_submit_button("Withdraw")
        
        if submitted:
            # Withdraw function uses session state account/pin
            withdraw_money(st.session_state.acc_no, st.session_state.pin, int(amount))

def render_show_details(user_data):
    """Renders the user account details."""
    st.header("📋 Account Details")
    
    # Display the details in a nice format
    st.table([
        {"Field": key.replace('_', ' ').title(), "Value": value}
        for key, value in user_data.items()
    ])

def render_update_details(user_data):
    """Renders the update details form."""
    st.header("🔄 Update Account Details")
    st.info("You *cannot* change your Account Number. Enter a new value or leave blank to keep the current one.")

    with st.form("update_form"):
        # Use current values as defaults
        new_name = st.text_input("Name", value=user_data['name'])
        new_email = st.text_input("Email", value=user_data['email'])
        # Display phone and pin as strings for input
        new_phone_no_str = st.text_input(f"Phone Number (Current: {user_data['phone No.']})")
        new_pin_str = st.text_input(f"Pin (Current: {'*' * 4})", type="password")

        submitted = st.form_submit_button("Update Details")
        
        if submitted:
            # Call the update logic function
            update_details_logic(
                st.session_state.acc_no, 
                st.session_state.pin, 
                new_name, 
                new_email, 
                new_phone_no_str, 
                new_pin_str
            )
            # Re-run to refresh user data after update
            st.rerun() 

def render_delete_account():
    """Renders the delete account confirmation."""
    st.header("🗑 Delete Account")
    st.warning("⚠ *Warning:* This action is irreversible. You will lose all your data and balance.")
    
    if st.button("Confirm Delete Account"):
        delete_account_logic(st.session_state.acc_no, st.session_state.pin)

# --- Main Streamlit App Logic ---

def main():
    st.set_page_config(page_title="Simple Bank", layout="centered")

    # Initialize session state variables
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'menu' not in st.session_state:
        st.session_state.menu = "Home"

    # --- Sidebar Navigation and Login ---
    
    # If not logged in, show login and create account options
    if not st.session_state.logged_in:
        
        # Radio buttons for initial menu
        initial_action = st.sidebar.radio("Select Option:", ("Home", "Create Account"), key='initial_action')
        st.session_state.menu = initial_action
        
        # Show login form
        render_login()
    
    # If logged in, show transaction menu and logout
    else:
        # Re-fetch the user data every time the page loads or reruns
        user_data = find_user(st.session_state.acc_no, st.session_state.pin)
        
        if not user_data:
            # Should not happen unless data file was externally modified
            st.session_state.logged_in = False
            st.error("Account not found. Logging out.")
            st.rerun()
            return

        render_transaction_menu(user_data)
        
        if st.sidebar.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.menu = "Home"
            st.rerun()

    # --- Main Content Area Rendering ---
    
    if st.session_state.menu == "Home":
        render_home()
    
    elif st.session_state.menu == "Create Account":
        render_create_account()

    # Logged in transactions
    elif st.session_state.logged_in:
        user_data = find_user(st.session_state.acc_no, st.session_state.pin) # Re-fetch current data
        
        if st.session_state.menu == "Deposit Money":
            render_deposit()
        
        elif st.session_state.menu == "Withdraw Money":
            render_withdraw()
            
        elif st.session_state.menu == "Show Details":
            render_show_details(user_data)
            
        elif st.session_state.menu == "Update Details":
            render_update_details(user_data)
            
        elif st.session_state.menu == "Delete Account":
            render_delete_account()

if __name__== "_main_":
    # Ensure the database file exists on startup if it doesn't already
    if not Path(DATABASE_FILE).exists():
        update_data([])
        st.success(f"Created initial *{DATABASE_FILE}* file.")

    main()