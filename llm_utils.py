import ollama
import streamlit as st

OLLAMA_MODEL = 'phi'
OLLAMA_BASE_URL = 'http://localhost:11434'

def generate_response(user_query):
    """
    Constructs a prompt and gets a response from the Ollama model.
    """
    context = st.session_state.get('full_text')
    
    if not context:
        return "Please upload a financial document first to get started."

    prompt = f"""
    You are a financial document Q&A assistant. Your task is to answer user questions based ONLY on the provided financial data. If the information is not in the document, state that you cannot find the answer in the provided context.
    
    Financial Document Data:
    ---
    {context}
    ---
    
    User Question:
    {user_query}
    
    Answer:
    """
    
    try:
        response = ollama.chat(
            model=OLLAMA_MODEL,
            messages=[
                {'role': 'system', 'content': 'You are a helpful assistant.'},
                {'role': 'user', 'content': prompt}
            ],
            options={'temperature': 0.1}
        )
        return response['message']['content']
    except Exception as e:
        st.error(f"Could not connect to Ollama. Please ensure Ollama is running and the model '{OLLAMA_MODEL}' is pulled. Error: {e}")
        return None