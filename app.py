import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
from PyPDF2 import PdfReader
from PIL import Image

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(
    page_title="AI Assistant Pro",
    page_icon="🤖",
    layout="wide"
)

st.sidebar.title("🤖 AI Assistant Pro")
st.sidebar.write("Powered by Gemini AI")
mode = st.sidebar.selectbox(
    "Select Mode",
    [
        "General Chat",
        "Resume Analyzer",
        "Interview Coach",
        "Image Analyzer"
    ]
)

uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)
resume_text = ""

if uploaded_file is not None:
    pdf_reader = PdfReader(uploaded_file)

    for page in pdf_reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text

    st.success("Resume uploaded successfully!")
    if st.button("Analyze Resume"):

        prompt = f"""
        Analyze this resume and provide:

        1. Resume Score out of 100
        2. Key Skills
        3. Missing Skills
        4. Improvement Suggestions

        Resume:

        {resume_text}
        """

        response = model.generate_content(prompt)

        st.subheader("Resume Analysis")

        st.write(response.text)
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask me anything...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    response = model.generate_content(prompt)

    with st.chat_message("assistant"):
        st.markdown(response.text)

    st.session_state.messages.append(
        {"role": "assistant", "content": response.text}
    )

    