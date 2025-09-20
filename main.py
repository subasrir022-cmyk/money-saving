import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="Smart Finance Login", page_icon="🔐", layout="centered")

# --- Initialize session ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# --- Login Page ---
def login_page():
    st.markdown(
        """
        <h1 style='text-align:center; color:#00C9A7;'>
            🔐 Welcome to Smart Finance
        </h1>
        <p style='text-align:center; color:gray;'>
            Please login to continue
        </p>
        """,
        unsafe_allow_html=True
    )

    with st.form("login_form", clear_on_submit=True):
        username = st.text_input("👤 Username")
        password = st.text_input("🔑 Password", type="password")
        login_btn = st.form_submit_button("🚀 Login")

        if login_btn:
            # Accept any username/password
            st.session_state.logged_in = True
            st.session_state.username = username if username else "Guest"
            st.success(f"✅ Welcome, {st.session_state.username}!")
            st.experimental_rerun()
    # ---------------- MAIN DASHBOARD ---------------- #import streamlit as st

# Page config
st.set_page_config(page_title="Smart Finance Login", page_icon="🔐", layout="centered")

# --- Initialize session ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# --- Login Page ---
def login_page():
    st.markdown(
        """
        <h1 style='text-align:center; color:#00C9A7;'>
            🔐 Welcome to Smart Finance
        </h1>
        <p style='text-align:center; color:gray;'>
            Please login to continue
        </p>
        """,
        unsafe_allow_html=True
    )

    with st.form("login_form", clear_on_submit=True):
        username = st.text_input("👤 Username")
        password = st.text_input("🔑 Password", type="password")
        login_btn = st.form_submit_button("🚀 Login")

        if login_btn:
            # Accept any username/password
            st.session_state.logged_in = True
            st.session_state.username = username if username else "Guest"
            st.success(f"✅ Welcome, {st.session_state.username}!")
            st.rerun()

# --- Main App / Dashboard ---
def dashboard():
    st.sidebar.success(f"Logged in as: {st.session_state.username}")
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()
    st.title("📊 Dashboard")
    st.write("Your finance tracker starts here!")

# --- Execution ---
if not st.session_state.logged_in:
    login_page()
else:
    dashboard()
    st.title("📊 Monthly Expenses vs Savings")
    st.caption(f"Welcome {st.session_state.username if st.session_state.username else 'Guest'} 👋")

    months = ["January", "February", "March", "April", "May"]

    expenses = []
    savings = []

    st.sidebar.header("💰 Enter Your Data")

    for month in months:
        exp = st.sidebar.number_input(f"{month} - Expenses (₹)", min_value=0, value=0, step=1000)
        sav = st.sidebar.number_input(f"{month} - Savings (₹)", min_value=0, value=0, step=1000)
        expenses.append(exp)
        savings.append(sav)

    df = pd.DataFrame({
        "Month": months,
        "Expenses": expenses,
        "Savings": savings
    })

    st.subheader("📋 Data Table")
    st.dataframe(df, use_container_width=True)

    fig, ax = plt.subplots()
    bar_width = 0.35
    x = range(len(df))

    ax.bar([i - bar_width/2 for i in x], df["Expenses"], bar_width, label="Expenses", color="orange")
    ax.bar([i + bar_width/2 for i in x], df["Savings"], bar_width, label="Savings", color="skyblue")

    ax.set_xlabel("Month")
    ax.set_ylabel("Amount (₹)")
    ax.set_title("Monthly Expenses vs Savings")
    ax.set_xticks(x)
    ax.set_xticklabels(df["Month"])
    ax.legend()

    st.pyplot(fig)

    if st.button("Logout", key="logout_main"):
        st.session_state.logged_in = False
        st.experimental_rerun()