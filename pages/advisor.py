import streamlit as st
from database.db import get_cases, update_status
from core.llm import generate_advisor_summary
import json
import time

PASSWORD = "advisor123"

def auto_refresh(interval=30):
    time.sleep(interval)
    st.rerun()

def run_advisor():

    pwd = st.text_input("Enter Advisor Password", type="password")

    if pwd != PASSWORD:
        st.stop()

    st.title("Advisor Dashboard")

    # Auto refresh every 30 seconds
    if "last_refresh" not in st.session_state:
        st.session_state.last_refresh = time.time()

    if time.time() - st.session_state.last_refresh > 30:
        st.session_state.last_refresh = time.time()
        st.rerun()

    cases = get_cases()

    for case in cases:

        case_id = case[0]
        first = case[1]
        last = case[2]
        phone = case[4]
        extracted_json = case[7]
        path = case[10]
        status = case[11]

        name = f"{first} {last}"

        with st.expander(f"Case {case_id} | {name} | {path.upper()} | {status}"):

            extracted = json.loads(extracted_json)

            summary = generate_advisor_summary(extracted)
            st.write(summary)

            st.subheader("Fund Details")

            for fund in extracted["funds"]:
                st.write(f"""
                **{fund['fund_name']}**
                - Market Value: ${fund['market_value']:,.2f}
                - Book Value: ${fund['book_value']:,.2f}
                - MER: {fund['mer']}%
                """)

            if st.button("Mark as Contacted", key=f"contact_{case_id}"):
                update_status(case_id, "contacted")
                st.success("Marked as Contacted")
                st.rerun()

            note = st.text_area("Resolution Note", key=f"note_{case_id}")

            if st.button("Mark as Resolved", key=f"resolve_{case_id}"):
                update_status(case_id, "resolved", note)
                st.success("Marked as Resolved")
                st.rerun()