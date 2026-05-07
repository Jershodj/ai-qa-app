import streamlit as st
from PyPDF2 import PdfReader
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)

model = genai.GenerativeModel("models/gemini-flash-lite-latest")

# Streamlit UI
st.title("AI PDF Question Answering App")

uploaded_file = st.file_uploader("Upload a PDF file", type="pdf")

user_question = st.text_input("Ask a question about the PDF")

# Extract PDF text
pdf_text = ""

if uploaded_file is not None:
    pdf_reader = PdfReader(uploaded_file)

    for page in pdf_reader.pages:
        pdf_text += page.extract_text()
        pdf_text = pdf_text[:5000]

# Ask button
if st.button("Ask Question"):

    if uploaded_file is None:
        st.warning("Please upload a PDF file.")

    elif user_question == "":
        st.warning("Please enter a question.")

    else:
        prompt = f"""
        Answer the question only from the provided PDF content.

        PDF Content:
        {pdf_text}

        Question:
        {user_question}
        """

        with st.spinner("Thinking..."):
            response = model.generate_content(prompt)

            st.subheader("Answer")
            st.write(response.text)