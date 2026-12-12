import streamlit as st

st.title("Usman's Expense Tracker")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

new_expense = st.number_input("Enter expense amount", min_value=0, step=100)

if st.button("Add Expense"):
    if new_expense > 0:
        st.session_state.expenses.append(new_expense)
        st.success(f"Added ₦{new_expense}")

if st.session_state.expenses:
    st.write("### Your Expenses")
    for i, exp in enumerate(st.session_state.expenses, 1):
        st.write(f"{i}. ₦{exp}")
    
    total = sum(st.session_state.expenses)
    st.write(f"**Total: ₦{total}**")
else:
    st.info("No expenses added yet.")
