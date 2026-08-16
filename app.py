# ==========================================
# Lab 6 - Streamlit: Online Billing Software System
# ==========================================

# Step 3: Import the Streamlit module
import streamlit as st
from datetime import datetime

# Page Configuration
st.set_page_config(
    page_title="QuickBill - Online Billing System",
    page_icon="💳",
    layout="centered"
)

# Session state initialization
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "show_invoice" not in st.session_state:
    st.session_state.show_invoice = False
if "invoice_data" not in st.session_state:
    st.session_state.invoice_data = {}

CORRECT_PASSWORD = "admin123"  # Set your password here

# ── STEP 1: LOGIN FORM ──────────────────────────────────────────────
st.title("⚡ QuickBill - Online Billing & Invoicing System")
st.subheader("Merchant & Customer Billing Login Portal")
st.markdown("---")

if not st.session_state.logged_in:
    st.markdown("### 🔐 User Credentials")

    user_name = st.text_input("Customer / Merchant Name", placeholder="e.g. John Doe")
    billing_id = st.text_input("Billing Account ID", placeholder="e.g. BILL-99241")
    password = st.text_input("Security PIN / Password", type="password", placeholder="Enter your password")

    login_button = st.button("🔑 Login to Billing Portal", type="primary", use_container_width=True)

    if login_button:
        if user_name.strip() == "" or billing_id.strip() == "" or password.strip() == "":
            st.error("❌ Please enter all required details (Name, Billing ID, and Password)!")
        elif password != CORRECT_PASSWORD:
            st.error("🔒 Wrong Password! Access Denied. Please try again.")
        else:
            st.session_state.logged_in = True
            st.session_state.user_name = user_name
            st.session_state.billing_id = billing_id
            st.rerun()

# ── STEP 2: BILLING DETAILS (shown only after login) ─────────────────
elif st.session_state.logged_in and not st.session_state.show_invoice:
    st.success(f"✅ Welcome, **{st.session_state.user_name}** (ID: `{st.session_state.billing_id}`)")
    st.balloons()
    st.markdown("---")
    st.markdown("### 📦 Itemized Billing Details")

    col1, col2 = st.columns(2)
    with col1:
        item_name = st.text_input("Item / Service Description", value="Cloud Server Hosting Plan")
        item_price = st.number_input("Unit Price ($)", min_value=0.0, value=150.00, step=10.00)
    with col2:
        item_qty = st.number_input("Quantity", min_value=1, value=2, step=1)
        payment_method = st.selectbox("Payment Method", ["Credit Card", "UPI / Instant Pay", "Bank Transfer", "Cash"])

    st.markdown("---")

    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("� Generate Invoice", type="primary", use_container_width=True):
            subtotal = item_price * item_qty
            tax_amount = subtotal * 0.18
            grand_total = subtotal + tax_amount
            st.session_state.invoice_data = {
                "item_name": item_name,
                "item_price": item_price,
                "item_qty": item_qty,
                "payment_method": payment_method,
                "subtotal": subtotal,
                "tax_amount": tax_amount,
                "grand_total": grand_total,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            }
            st.session_state.show_invoice = True
            st.rerun()
    with col_b:
        if st.button("� Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.show_invoice = False
            st.rerun()

# ── STEP 3: INVOICE (shown only after billing details submitted) ──────
elif st.session_state.show_invoice:
    d = st.session_state.invoice_data
    st.success(f"✅ Logged in as **{st.session_state.user_name}** (ID: `{st.session_state.billing_id}`)")
    st.markdown("---")
    st.info("### 🧾 Official Tax Invoice Breakdown")

    st.markdown(f"""
| Field | Information |
| :--- | :--- |
| **Customer Name** | `{st.session_state.user_name}` |
| **Billing Account ID** | `{st.session_state.billing_id}` |
| **Item Description** | {d['item_name']} |
| **Unit Price** | ${d['item_price']:.2f} |
| **Quantity** | {d['item_qty']} |
| **Subtotal** | ${d['subtotal']:.2f} |
| **Tax Rate (18%)** | ${d['tax_amount']:.2f} |
| **Grand Total Payable** | **${d['grand_total']:.2f}** |
| **Payment Method** | `{d['payment_method']}` |
| **Invoice Timestamp** | `{d['timestamp']}` |
| **Transaction Status** | 🟢 **PAID & VERIFIED** |
    """)

    st.success("🎉 Billing Statement processed successfully. Thank you for your business!")
    st.markdown("---")

    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("🔙 Edit Billing Details", use_container_width=True):
            st.session_state.show_invoice = False
            st.rerun()
    with col_b:
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.show_invoice = False
            st.rerun()
