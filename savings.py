import streamlit as st
import pandas as pd

def savings_page():
    st.title("🏦 Savings Goals")

    if "savings" not in st.session_state:
        st.session_state["savings"] = []

    with st.form("savings_form"):
        goal_name = st.text_input("Goal Name (e.g., Bike, Laptop)")
        target_amount = st.number_input("Target Amount (₹)", min_value=0.0, format="%.2f")
        saved_amount = st.number_input("Already Saved (₹)", min_value=0.0, format="%.2f")
        submitted = st.form_submit_button("Add Goal")

        if submitted and goal_name and target_amount > 0:
            st.session_state["savings"].append({
                "Goal": goal_name,
                "Target": target_amount,
                "Saved": saved_amount
            })
            st.success(f"✅ Goal '{goal_name}' added successfully!")

    if st.session_state["savings"]:
        df = pd.DataFrame(st.session_state["savings"])
        st.subheader("📊 Your Savings Goals")
        st.dataframe(df, use_container_width=True)

        for goal in st.session_state["savings"]:
            progress = min(goal["Saved"] / goal["Target"], 1.0)
            st.write(f"🎯 {goal['Goal']} — {goal['Saved']} / {goal['Target']} ₹")
            st.progress(progress)

        st.subheader("📈 Savings Progress")
        st.bar_chart(df.set_index("Goal")[["Target", "Saved"]])
    else:
        st.info("No goals added yet. Start by creating your first savings goal! 📝")