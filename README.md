Financial Document Q&A Assistant
This is a Streamlit-based application that allows you to upload financial documents (PDF, Excel, CSV) and ask questions about their content. It uses the Ollama framework to run a local large language model (LLM) for a private and secure Q&A experience.

Features
Document Upload: Supports financial documents in PDF, Excel (.xlsx, .xls), and CSV formats.

Data Extraction: Extracts text and identifies potential tables from the uploaded document.

Local LLM Integration: Connects to a local Ollama server to use an LLM for answering questions about the document's content.

Interactive Chat: Provides a simple chat interface to interact with the LLM assistant.

Prerequisites
Python 3.8+

Ollama: The Ollama server must be installed and running on your machine. You can download it from https://ollama.ai/download.

Setup and Installation
Follow these steps to get the application running on your local machine.

1. Clone the Repository
First, clone this repository to your local machine using git:

git clone [https://github.com/your-username/your-repository.git](https://github.com/your-username/your-repository.git)
cd your-repository

2. Create a Virtual Environment (Recommended)
While you don't need to commit the virtual environment folder, it's best practice to create one to manage your project's dependencies separately.

# For macOS / Linux
python3 -m venv venv

# For Windows
python -m venv venv

3. Activate the Virtual Environment
# For macOS / Linux
source venv/bin/activate

# For Windows
venv\Scripts\activate

4. Install Dependencies
Install all the required Python libraries using the requirements.txt file:

pip install -r requirements.txt

5. Run Ollama
Before starting the app, you must have the Ollama server running. In your terminal, start the server:

ollama run phi

This will download and run the phi model, which is used by this application. Leave this terminal window open.

6. Run the Streamlit Application
In a new terminal window (with your virtual environment still active), run the Streamlit app:

streamlit run app.py

This will automatically open the application in your web browser.

Usage
Upload a document: Use the file uploader in the sidebar to upload a PDF, Excel, or CSV file.

Wait for processing: The app will process the document and display the extracted text and tables in the sidebar.

Ask a question: Use the chat box at the bottom of the page to ask questions related to the document's content. The assistant will provide an answer based on the data you uploaded.

File Structure
app.py: The main Streamlit application file.

data_processing.py: Contains functions for handling different file types and extracting data.

llm_utils.py: Handles the interaction with the Ollama LLM.

requirements.txt: Lists all the Python libraries required to run the application.

README.md: This file, providing project information and setup instructions.