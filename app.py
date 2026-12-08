import os
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(
    page_title="MBA Study Assistant",
    page_icon="📚",
    layout="centered",
)

st.title("📚 MBA Study Assistant")
st.caption("Your AI-powered study partner for MBA subjects")
st.write(
    "Understand management, marketing, finance, accounting, economics and other "
    "MBA topics in clear, student-friendly language."
)

with st.sidebar:
    st.header("Settings")
    api_key = st.text_input(
        "Google Gemini API key",
        type="password",
        help="Enter your own key for this session. It is not saved in this project.",
    )
    model_name = st.selectbox(
        "AI model",
        options=["gemini-2.5-flash", "gemini-2.0-flash"],
        index=0,
    )
    st.caption("Your API key is used only to send your request to Google Gemini.")

mode = st.radio(
    "What would you like help with?",
    ["Explain a topic", "Make short notes", "Create a quiz", "Answer an exam question"],
    horizontal=False,
)

subject = st.selectbox(
    "Select your MBA subject",
    [
        "Principles of Management",
        "Marketing Management",
        "Financial Management",
        "Managerial Economics",
        "Accounting and Finance",
        "Business Communication",
        "Human Resource Management",
        "Business Analytics",
        "Other",
    ],
)

topic = st.text_area(
    "Enter your topic or question",
    placeholder="Example: Explain the 4Ps of marketing with examples.",
    height=130,
)

level = st.selectbox(
    "Answer style",
    ["Very simple language", "Exam-ready answer", "Detailed explanation"],
)

extra = st.text_input(
    "Optional instruction",
    placeholder="Example: Use bullet points and one Indian company example.",
)

def build_prompt():
    instructions = {
        "Explain a topic": "Explain the topic step by step. Define important terms and give a simple example.",
        "Make short notes": "Prepare concise revision notes with headings and bullet points. Highlight key terms.",
        "Create a quiz": "Create 5 multiple-choice questions. Give four options for each, then provide the answer key with short explanations at the end.",
        "Answer an exam question": "Write a well-structured exam answer with an introduction, main points, examples, and a short conclusion.",
    }
    return f"""
You are an MBA Study Assistant.
Subject: {subject}
Student's request: {topic}
Task: {instructions[mode]}
Preferred style: {level}
Additional instruction: {extra if extra.strip() else "None"}
Use clear, accurate, student-friendly language. Explain abbreviations when first used.
If the question is ambiguous, briefly state your assumption. Do not invent facts, citations,
statistics, or textbook quotations. If uncertain, say so.
"""

if st.button("✨ Generate answer", type="primary", use_container_width=True):
    if not topic.strip():
        st.warning("Please enter a topic or question first.")
    elif not api_key.strip() and not os.getenv("GEMINI_API_KEY"):
        st.error("Please enter your Gemini API key in the sidebar.")
    else:
        try:
            key = api_key.strip() or os.getenv("GEMINI_API_KEY")
            with st.spinner("Preparing your study answer..."):
                client = genai.Client(api_key=key)
                response = client.models.generate_content(
                    model=model_name,
                    contents=build_prompt(),
                    config=types.GenerateContentConfig(
                        temperature=0.4,
                        max_output_tokens=1800,
                    ),
                )
            answer = response.text or "The AI did not return text. Please try again."
            st.subheader("Your study answer")
            st.markdown(answer)
            st.download_button(
                "⬇️ Download answer as text",
                data=answer,
                file_name="mba_study_answer.txt",
                mime="text/plain",
            )
            st.caption("Study tip: verify important facts with your class notes and prescribed textbooks.")
        except Exception as exc:
            st.error("The request could not be completed. Check your internet connection and API key, then try again.")
            st.caption(f"Technical detail: {type(exc).__name__}")

with st.expander("How to use this app"):
    st.markdown(
        "1. Add your Gemini API key in the sidebar.\n"
        "2. Select an MBA subject and the type of help you need.\n"
        "3. Enter a topic or question.\n"
        "4. Choose the answer style and click **Generate answer**.\n"
        "5. Review the answer and download it if needed."
    )

st.divider()
st.caption("Built as an MBA AI Capstone Project | Kamna Pandey")
