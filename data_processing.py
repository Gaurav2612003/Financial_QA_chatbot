import pandas as pd
import fitz  # PyMuPDF
import re

def process_document(uploaded_file):
    """
    Determines file type and processes accordingly.
    Returns extracted tables (as markdown strings) and full text.
    """
    file_type = uploaded_file.name.split('.')[-1].lower()
    
    if file_type == 'pdf':
        return process_pdf(uploaded_file)
    elif file_type in ['xls', 'xlsx']:
        return process_excel(uploaded_file)
    elif file_type == 'csv':
        return process_csv(uploaded_file)
    else:
        return [], "Unsupported file type. Please upload a PDF, Excel, or CSV."

def process_pdf(uploaded_file):
    """
    Extracts tables and text from a PDF.
    """
    try:
        doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
        full_text = ""
        for page in doc:
            full_text += page.get_text() + "\n"
        
        # Simple regex-based table extraction (can be improved)
        potential_table_data = []
        for line in full_text.split('\n'):
            if re.search(r'\d+[\.,]\d{2}', line) and len(line.split()) > 2:
                potential_table_data.append(line)

        tables = ["\n".join(potential_table_data)] if potential_table_data else []
        
        return tables, full_text
    except Exception as e:
        print(f"Error processing PDF: {e}")
        return [], None

def process_excel(uploaded_file):
    """
    Reads an Excel file into a Pandas DataFrame.
    """
    try:
        df = pd.read_excel(uploaded_file)
        markdown_table = df.to_markdown(index=False)
        return [markdown_table], markdown_table
    except Exception as e:
        print(f"Error processing Excel file: {e}")
        return [], None

def process_csv(uploaded_file):
    """
    Reads a CSV file into a Pandas DataFrame.
    """
    try:
        df = pd.read_csv(uploaded_file)
        markdown_table = df.to_markdown(index=False)
        return [markdown_table], markdown_table
    except Exception as e:
        print(f"Error processing CSV file: {e}")
        return [], None