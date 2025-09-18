import streamlit as st
import pandas as pd
from data_processing import process_document
from llm_utils import generate_response

# Streamlit UI ---
st.set_page_config(page_title="Financial Document Q&A Assistant", layout="wide")
st.title("Financial Document Q&A Assistant")


if "messages" not in st.session_state:
    st.session_state.messages = []
if "data_tables" not in st.session_state:
    st.session_state.data_tables = []
if "full_text" not in st.session_state:
    st.session_state.full_text = None

# Main Interface ---

with st.sidebar:
    st.header("1. Upload Document")
    uploaded_file = st.file_uploader(
        "Upload a financial PDF, Excel, or CSV file",
        type=["pdf", "xlsx", "xls", "csv"],
        help="Financial statements like Income Statements or Balance Sheets work best."
    )
    
    if uploaded_file:
        with st.spinner("Processing document..."):
            tables, full_text = process_document(uploaded_file)
            st.session_state.data_tables = tables
            st.session_state.full_text = full_text
            if full_text:
                st.success("Document processed successfully.")
            else:
                st.warning("Could not process the document or extract tables.")

    st.header("2. View Extracted Data")
    if st.session_state.data_tables:
        st.success("Document processed. Tables extracted:")
        for i, table_data in enumerate(st.session_state.data_tables):
            st.markdown(f"**Table {i+1}:**")
            st.text(table_data)
    else:
        st.info("Upload a file to see extracted data here.")

st.header("Ask Questions")
st.info("Example questions: 'What is the net revenue?', 'How much were the total expenses?', 'What is the profit for Q3?'")

# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle user input
if prompt := st.chat_input("Ask a question about the financial data..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get response from the assistant
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = generate_response(prompt)
            if response:
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})