from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    model_name="llama-3.1-8b-instant",  # ✅ updated model
    temperature=0.3,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

def analyze_resume(text):
    prompt = f"""
    You are an AI Resume Analyzer.

    Analyze the resume below and give:
    1. Summary
    2. Skills
    3. Missing Skills
    4. Improvements
    5. Job Roles

    Resume:
    {text}
    """

    response = llm.invoke(prompt)
    return response.content