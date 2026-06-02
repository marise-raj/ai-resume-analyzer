import streamlit as st
import groq
import os
import PyPDF2
import io

# Direct API key
import os
client = groq.Groq(api_key=os.environ.get("GROQ_API_KEY"))

# App Title
st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and get instant AI feedback!")

# Upload Resume
uploaded_file = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])

if uploaded_file:
    # Read PDF text
    pdf_reader = PyPDF2.PdfReader(io.BytesIO(uploaded_file.read()))
    resume_text = ""
    for page in pdf_reader.pages:
        resume_text += page.extract_text()

    st.success("✅ Resume uploaded successfully!")
    st.write("---")

    # Show extracted text
    with st.expander("See extracted resume text"):
        st.write(resume_text)

    # Analyze button
    if st.button("🔍 Analyze My Resume"):
        with st.spinner("AI is analyzing your resume..."):
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert HR recruiter and resume coach with 10 years experience. Analyze resumes and give honest, helpful feedback."
                    },
                    {
                        "role": "user",
                        "content": f"""Analyze this resume and give me:

1. RESUME SCORE (out of 100)
2. STRONG POINTS (what is good)
3. WEAK POINTS (what needs improvement)
4. MISSING SKILLS (what skills to add)
5. TOP 3 SUGGESTIONS (most important improvements)

Resume:
{resume_text}"""
                    }
                ]
            )

        # Show Results
        st.write("## 🤖 AI Analysis Result")
        st.write(response.choices[0].message.content)