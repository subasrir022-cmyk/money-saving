import streamlit as st
import pandas as pd

def expenses_page():
    st.title("💰 Manage Your Expenses")

    # Initialize session state
    if "expenses" not in st.session_state:
        st.session_state["expenses"] = []

    # Expense form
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

    # Show expenses table
    if st.session_state["expenses"]:
        df = pd.DataFrame(st.session_state["expenses"])
        st.subheader("📊 Expense History")
        st.dataframe(df, use_container_width=True)

        # Show chart
        st.subheader("📈 Expense Breakdown")
        exp_chart = df.groupby("Category")["Amount"].sum()
        st.bar_chart(exp_chart)
    else:
        st.info("No expenses added yet. Start by adding your first expense above! 📝")