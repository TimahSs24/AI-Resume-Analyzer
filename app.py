import streamlit as st
from PyPDF2 import PdfReader
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Create OpenAI client securely
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
st.title("SmartHire AI — Resume Analyzer")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")


def extract_text(file):
    pdf = PdfReader(file)
    text = ""
    for page in pdf.pages:
        text += page.extract_text()
    return text


# ✅ ONLY runs after file upload
if uploaded_file:
    resume_text = extract_text(uploaded_file)

    prompt = f"""
You are an expert technical recruiter and ATS system.

## ATS Score
Give a score out of 100.

## Strengths
Bullet points.

## Weaknesses
Bullet points.

## Skills Detected
List skills found.

## Missing Skills
Important skills missing.

## Job Role Fit
Best suited roles.

## Improvement Plan
Specific actionable steps.

Resume:
{resume_text}
"""

    if st.button("Analyze Resume"):
        with st.spinner("Analyzing resume..."):
            response = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[{"role": "user", "content": prompt}]
            )

            st.write(response.choices[0].message.content)
