import streamlit as st
from main import Bank

bank = Bank()

st.title("🏦 Simple Bank Management System")

menu = ["Create Account", "Deposit Money", "Withdraw Money", "View Details", "Update Details", "Delete Account"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Create Account":
    st.subheader("Create a New Account")
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=0)
    email = st.text_input("Email")
    pin = st.text_input("PIN (4 digits)", type="password")
    if st.button("Create"):
        result = bank.createaccount(name, age, email, pin)
        st.success(result if isinstance(result, str) else f"Account created! Number: {result['accountNo']}")

elif choice == "Deposit Money":
    st.subheader("Deposit Money")
    accnum = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)
    if st.button("Deposit"):
        st.success(bank.depositmoney(accnum, pin, amount))

elif choice == "Withdraw Money":
    st.subheader("Withdraw Money")
    accnum = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)
    if st.button("Withdraw"):
        st.success(bank.withdraw(accnum, pin, amount))

elif choice == "View Details":
    st.subheader("View Account Details")
    accnum = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    if st.button("View"):
        details = bank.showdetails(accnum, pin)
        if isinstance(details, dict):
            st.json(details)
        else:
            st.error(details)

elif choice == "Update Details":
    st.subheader("Update Account Details")
    accnum = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    new_name = st.text_input("New Name (Leave empty to skip)")
    new_email = st.text_input("New Email (Leave empty to skip)")
    new_pin = st.text_input("New PIN (Leave empty to skip)", type="password")
    if st.button("Update"):
        st.success(bank.updatedetails(accnum, pin, new_name or None, new_email or None, new_pin or None))

elif choice == "Delete Account":
    st.subheader("Delete Account")
    accnum = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    if st.button("Delete"):
        st.warning(bank.delete(accnum, pin))
