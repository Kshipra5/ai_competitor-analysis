import streamlit as st
from report import generate_report

st.set_page_config(page_title="AI Competitor Analysis", layout="wide")

st.title("📝 AI-driven Competitor Analysis")

# User input
company_name = st.text_input("Enter Your Company Name:")
competitors = st.text_area("Enter Competitors (comma separated):")

if st.button("Generate Report"):
    if company_name and competitors:
        competitor_list = [c.strip() for c in competitors.split(",")]
        with st.spinner("Generating report..."):
            report = generate_report(company_name, competitor_list)
        st.success("✅ Report Generated")
        st.subheader("Competitor Analysis Report")
        st.write(report)
    else:
        st.error("Please enter your company name and at least one competitor.")
