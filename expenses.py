import streamlit as st
import pandas as pd

# Dummy credentials (later SQLite use panna mudiyum)
USER_CREDENTIALS = {"admin": "admin123", "user": "pass123"}

# ---- EXPENSES PAGE ----
def expenses_page():
    st.title("💰 Manage Your Expenses")

    if "expenses" not in st.session_state:
        st.session_state["expenses"] = []

    with st.form("expense_form"):
        category = st.selectbox("Expense Category", ["Food", "Travel", "Bills", "Shopping", "Other"])
        amount = st.number_input("Amount (₹)", min_value=0.0, format="%.2f")
        note = st.text_input("Note (optional)")
        submitted = st.form_submit_button("Add Expense")

        if submitted and amount > 0:
            st.session_state["expenses"].append({
                "Category": category,
                "Amount": amount,
                "Note": note
            })
            st.success("✅ Expense added successfully!")

    if st.session_state["expenses"]:
        df = pd.DataFrame(st.session_state["expenses"])
        st.subheader("📊 Expense History")
        st.dataframe(df, use_container_width=True)

        st.subheader("📈 Expense Breakdown")
        exp_chart = df.groupby("Category")["Amount"].sum()
        st.bar_chart(exp_chart)
    else:
        st.info("No expenses added yet. Start by adding your first expense above! 📝")


# ---- LOGIN + FLOW ----
def login_page():
    st.title("🔐 Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username in USER_CREDENTIALS and USER_CREDENTIALS[username] == password:
            st.session_state["logged_in"] = True
            st.session_state["page"] = "Dashboard"
            st.success("✅ Login successful!")
        else:
            st.error("❌ Invalid username or password")


# ---- DASHBOARD ----
def dashboard_page():
    st.title("📊 Dashboard Preview")
    st.write("Here you'll get Savings, Tax, and Investment guidance.")

    if st.button("➡ Go to Expenses"):
        st.session_state["page"] = "Expenses"


# ---- MAIN APP ----
def main():
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False
    if "page" not in st.session_state:
        st.session_state["page"] = "Login"

    if not st.session_state["logged_in"]:
        login_page()
    else:
        if st.session_state["page"] == "Dashboard":
            dashboard_page()
        elif st.session_state["page"] == "Expenses":
            expenses_page()

# Run app
if __name__ == "__main__":
    main()