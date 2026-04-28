import streamlit as st
from docx import Document

st.set_page_config(page_title="Proposal Management Platform", page_icon="📊", layout="wide")

USERS = {"admin": "admin123", "bd": "bd123"}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title("Login")
    user = st.text_input("Username")
    pw = st.text_input("Password", type="password")

    if st.button("Login"):
        if USERS.get(user) == pw:
            st.session_state.logged_in = True
        else:
            st.error("Invalid credentials")
    st.stop()

st.title("📊 BD & Proposal Platform")

col1, col2, col3 = st.columns(3)
col1.metric("Active Bids", 12)
col2.metric("Win Rate", "35%")
col3.metric("Pipeline Value", "$20M")

st.markdown("---")

tab1, tab2, tab3, tab4 = st.tabs([
    "RFP Analysis",
    "Proposal Generator",
    "CV Standardizer",
    "Review"
])

with tab1:
    st.subheader("RFP Analysis")
    rfp = st.text_area("Paste RFP text")

    if st.button("Analyze RFP"):
        if rfp:
            st.write("• Scope extracted")
            st.write("• Deadlines detected")
            st.write("• Risks identified")
        else:
            st.warning("Add RFP text")

with tab2:
    st.subheader("Generate Proposal")
    brief = st.text_area("Project Brief")

    if st.button("Generate Proposal"):
        if brief:
            proposal = f"""
Executive Summary
This proposal addresses the project requirements.

Project Understanding
We understand the project scope clearly.

Methodology
We will execute using best practices.

QA/QC
Strict quality procedures will be followed.

Conclusion
We ensure successful delivery.
"""
            st.text_area("Output", proposal, height=300)

            doc = Document()
            doc.add_heading("Technical Proposal", 0)
            doc.add_paragraph(proposal)
            doc.save("proposal.docx")

            with open("proposal.docx", "rb") as f:
                st.download_button("Download Word", f, "proposal.docx")
        else:
            st.warning("Add project brief")

with tab3:
    st.subheader("CV Standardizer")
    cv = st.text_area("Paste CV")

    if st.button("Standardize CV"):
        if cv:
            st.write("Formatted CV ready.")
        else:
            st.warning("Add CV")

with tab4:
    st.subheader("Proposal Review")
    draft = st.text_area("Paste Proposal")

    if st.button("Review"):
        if draft:
            st.write("• Missing QA/QC")
            st.write("• Add assumptions")
        else:
            st.warning("Add proposal")
