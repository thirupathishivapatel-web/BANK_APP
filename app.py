import streamlit as st
import BankApplication

# Page configuration
st.set_page_config(
    page_title="SBI Bank Dashboard",
    page_icon="🏦",
    layout="wide"
)

# Initialize Bank Object
if "bank" not in st.session_state:
    st.session_state.bank = BankApplication()

bank = st.session_state.bank


# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.main-title{
    font-size:42px;
    font-weight:bold;
    color:#004080;
}

.subtitle{
    font-size:18px;
    color:gray;
}

.card{
    padding:20px;
    border-radius:12px;
    background-color:#f8f9fa;
    box-shadow:0 4px 10px rgba(0,0,0,0.1);
    margin-bottom:20px;
}

.stButton>button{
    background-color:#004080;
    color:white;
    border-radius:8px;
    height:40px;
    width:100%;
}

</style>
""", unsafe_allow_html=True)


# ---------------- TITLE ----------------
st.markdown('<p class="main-title">🏦 State Bank of India - Banking Dashboard</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Secure Digital Banking System</p>', unsafe_allow_html=True)

st.write("---")


# ---------------- SIDEBAR ----------------
st.sidebar.title("🏦 SBI Banking")

menu = st.sidebar.radio(
    "Navigation",
    [
        "📊 Dashboard",
        "👤 Create Account",
        "💰 Deposit Money",
        "💸 Withdraw Money",
        "🔍 Check Balance"
    ]
)


# ---------------- DASHBOARD ----------------
if menu == "📊 Dashboard":

    st.subheader("Bank Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("🏦 Bank Name", bank.bank_name)
    col2.metric("👥 Total Accounts", len(bank.accounts))
    col3.metric("💻 System Status", "Active")

    st.write("")

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.write("### Welcome to SBI Digital Banking")
    st.write("This application allows you to:")
    st.write("✔ Create new bank accounts")
    st.write("✔ Deposit money")
    st.write("✔ Withdraw money")
    st.write("✔ Check account balance")
    st.markdown('</div>', unsafe_allow_html=True)


# ---------------- CREATE ACCOUNT ----------------
elif menu == "👤 Create Account":

    st.subheader("Create New Account")

    col1, col2 = st.columns(2)

    name = col1.text_input("Account Holder Name")
    acc_no = col2.text_input("Account Number")

    balance = st.number_input("Initial Balance", min_value=0)

    if st.button("Create Account"):

        bank.create_account(name, acc_no, balance)

        st.success("✅ Account Created Successfully")


# ---------------- DEPOSIT ----------------
elif menu == "💰 Deposit Money":

    st.subheader("Deposit Money")

    col1, col2 = st.columns(2)

    acc_no = col1.text_input("Account Number")
    amount = col2.number_input("Deposit Amount", min_value=0)

    if st.button("Deposit"):

        result = bank.deposit(acc_no, amount)

        st.success(result)


# ---------------- WITHDRAW ----------------
elif menu == "💸 Withdraw Money":

    st.subheader("Withdraw Money")

    col1, col2 = st.columns(2)

    acc_no = col1.text_input("Account Number")
    amount = col2.number_input("Withdraw Amount", min_value=0)

    if st.button("Withdraw"):

        result = bank.withdraw(acc_no, amount)

        st.success(result)


# ---------------- CHECK BALANCE ----------------
elif menu == "🔍 Check Balance":

    st.subheader("Check Account Balance")

    acc_no = st.text_input("Enter Account Number")

    if st.button("Check Balance"):

        balance = bank.check_balance(acc_no)

        st.success(f"💳 Current Balance: ₹ {balance}")