import streamlit as st
from src.parser import extract_text_from_pdf
from src.llm_utils import analyze_resume

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #1e1e2f, #0e1117);
    }
    .title {
        font-size: 40px;
        font-weight: bold;
        color: #6C63FF;
        text-align: center;
    }
    .sub {
        text-align: center;
        color: #aaa;
        margin-bottom: 20px;
    }
    .card {
        background-color: #1E1E2F;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0px 4px 20px rgba(0,0,0,0.3);
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="title">📄 AI Resume Analyzer</div>', unsafe_allow_html=True)
st.markdown('<div class="sub">Created by Radhika K J</div>', unsafe_allow_html=True)

# Upload section
st.markdown('<div class="card">', unsafe_allow_html=True)

uploaded_file = st.file_uploader("📂 Upload your resume (PDF)", type=["pdf"])

if uploaded_file:
    st.success("✅ File uploaded successfully!")

    if st.button("🚀 Analyze Resume"):
        with st.spinner("Analyzing your resume..."):
            text = extract_text_from_pdf(uploaded_file)

            if text.strip() == "":
                st.error("❌ Could not extract text from PDF")
            else:
                result = analyze_resume(text)

                st.markdown('</div>', unsafe_allow_html=True)

                st.markdown("## 🔍 Analysis Result")
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.write(result)
                st.markdown('</div>', unsafe_allow_html=True)