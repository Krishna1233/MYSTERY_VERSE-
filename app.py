
import streamlit as st

st.set_page_config(
    page_title="MYSTERYVERSE",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 MYSTERYVERSE")
st.subheader("Enter the World of Unsolved Mysteries")

st.markdown("""
### Every mystery has a hidden truth.

Discover clues, investigate evidence,
uncover secrets and solve mysterious cases.

**Your investigation begins here.**
""")

if st.button("Start Investigation"):
    st.info("The Mystery Engine is coming soon!")
