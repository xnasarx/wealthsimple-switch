import os
import sys
import streamlit as st
from dotenv import load_dotenv

# Ensure project root is in path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Load environment variables FIRST
load_dotenv()

st.set_page_config(
    page_title="Wealthsimple Switch",
    page_icon="💰",
    layout="wide"
)

# Debug (remove later)
st.write("API Key Loaded:", os.getenv("ANTHROPIC_API_KEY") is not None)

# Inject Wealthsimple styles
with open("assets/styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.sidebar.title("Wealthsimple Switch")

page = st.sidebar.radio(
    "Navigate",
    ["Customer", "Advisor Login"]
)

if page == "Customer":
    from pages.customer import run_customer
    run_customer()
else:
    from pages.advisor import run_advisor
    run_advisor()