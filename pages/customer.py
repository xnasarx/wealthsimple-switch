import streamlit as st
from core.extractor import extract_pdf
from core.calculator import calculate_fees
from core.triage import assign_path
from database.db import init_db, insert_case
import tempfile
import json
from datetime import datetime

init_db()

def run_customer():

    if "step" not in st.session_state:
        st.session_state.step = 1

    if st.session_state.step == 1:
        st.title("Wealthsimple Switch")

        st.session_state.first = st.text_input("First Name")
        st.session_state.last = st.text_input("Last Name")
        st.session_state.email = st.text_input("Email")
        st.session_state.phone = st.text_input("Phone")
        st.session_state.age = st.number_input("Age", min_value=18)

        if st.button("Continue"):
            st.session_state.step = 2
            st.rerun()

    elif st.session_state.step == 2:

        uploaded = st.file_uploader("Upload Mutual Fund Statement (PDF)")

        if uploaded:
            with tempfile.NamedTemporaryFile(delete=False) as tmp:
                tmp.write(uploaded.read())
                st.session_state.pdf_path = tmp.name

            try:
                data = extract_pdf(st.session_state.pdf_path)
                st.session_state.extracted = data
                st.session_state.step = 3
                st.rerun()
            except Exception:
                st.error("Extraction failed. Please try again.")

    elif st.session_state.step == 3:

        df, total_fee, projection = calculate_fees(st.session_state.extracted)
        st.session_state.total_fee = total_fee
        st.session_state.projection = projection

        st.subheader(f"You're paying ${total_fee:,.2f} annually in fees")

        chart_data = {
            "Year": [],
            "Current Fees": [],
            "Wealthsimple 0.5%": []
        }

        for year, values in projection.items():
            chart_data["Year"].append(year)
            chart_data["Current Fees"].append(values["current"])
            chart_data["Wealthsimple 0.5%"].append(values["wealthsimple"])

        st.bar_chart(chart_data, x="Year")

        if st.button("Continue"):
            st.session_state.step = 4
            st.rerun()

    elif st.session_state.step == 4:

        account = st.selectbox("Account Type", ["RRSP", "TFSA", "Non-Registered"])
        gain = st.selectbox("Investment Value Higher Than Original?", ["Yes", "No"])
        bank = st.selectbox("Purchased via Bank Advisor in Last 7 Years?", ["Yes", "No"])

        if st.button("Submit"):
            path, reasoning = assign_path(account, gain, bank)
            st.session_state.path = path
            st.session_state.reasoning = reasoning

            insert_case((
                st.session_state.first,
                st.session_state.last,
                st.session_state.email,
                st.session_state.phone,
                st.session_state.age,
                st.session_state.pdf_path,
                json.dumps(st.session_state.extracted),
                st.session_state.total_fee,
                reasoning,
                path,
                datetime.utcnow().isoformat()
            ))

            st.session_state.step = 5
            st.rerun()

    elif st.session_state.step == 5:

        if st.session_state.path == "green":
            st.success("Your transfer is straightforward!")

            st.link_button("Start My Transfer", "https://wealthsimple.com/transfer")

        else:
            st.warning("An advisor will contact you within 24 hours.")
            st.text_input("Confirm Phone Number", st.session_state.phone)