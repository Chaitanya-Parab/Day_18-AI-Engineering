
import os

import streamlit as st
from dotenv import load_dotenv

from chains import explain_topic
from direct_api import explain_topic_direct


# Load environment variables
load_dotenv()


# Page configuration
st.set_page_config(
    page_title="Topic Explainer AI",
    page_icon="🧠",
    layout="centered",
)


# Custom styling
st.markdown("""
<style>
    .stApp {
        background-color: #f5f8ff;
    }

    .main-title {
        font-size: 42px;
        font-weight: 700;
        color: #2563eb;
        text-align: center;
    }

    .subtitle {
        text-align: center;
        color: #64748b;
        margin-bottom: 30px;
    }

    div.stButton > button {
        border-radius: 10px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)


# Initialize session state
if "result" not in st.session_state:
    st.session_state.result = None

if "topic_input" not in st.session_state:
    st.session_state.topic_input = ""


def clear_app():
    """Clear input and generated results."""
    st.session_state.topic_input = ""
    st.session_state.result = None


# Header
st.markdown(
    '<p class="main-title">🧠 Topic Explainer AI</p>',
    unsafe_allow_html=True,
)

st.markdown(
    '<p class="subtitle">'
    'Learn anything with LangChain and Gemini'
    '</p>',
    unsafe_allow_html=True,
)


# Introduction
with st.expander("How does this application work?"):
    st.write(
        "Enter a topic and select your knowledge level. "
        "The application generates a personalized explanation "
        "with key points and a real-world example."
    )

    st.code(
        "Prompt Template → Gemini Model → Output Parser",
        language="text",
    )


# User inputs
st.subheader("Enter your learning topic")

topic = st.text_input(
    "Topic",
    key="topic_input",
    placeholder="Example: What is LangChain?",
)

level = st.selectbox(
    "Knowledge level",
    ["Beginner", "Intermediate", "Advanced"],
)

mode = st.radio(
    "Select implementation",
    [
        "LangChain",
        "Direct Gemini API",
        "Compare Both",
    ],
    horizontal=True,
)


# Buttons
col1, col2 = st.columns(2)

with col1:
    generate = st.button(
        "🚀 Explain Topic",
        type="primary",
        use_container_width=True,
    )

with col2:
    st.button(
        "🗑️ Clear",
        on_click=clear_app,
        use_container_width=True,
    )


# Generate explanation
if generate:

    if not topic.strip():
        st.warning("Please enter a topic.")

    elif not os.getenv("GOOGLE_API_KEY"):
        st.error(
            "Gemini API key not found. "
            "Add GOOGLE_API_KEY to your .env file."
        )

    else:
        # Remove any previous answer before generating
        st.session_state.result = None

        try:
            if mode == "LangChain":
                with st.spinner("Generating with LangChain..."):
                    answer = explain_topic(topic, level)

                st.session_state.result = {
                    "mode": mode,
                    "answer": answer,
                }

            elif mode == "Direct Gemini API":
                with st.spinner("Generating with Gemini API..."):
                    answer = explain_topic_direct(topic, level)

                st.session_state.result = {
                    "mode": mode,
                    "answer": answer,
                }

            else:
                with st.spinner("Comparing both implementations..."):

                    langchain_answer = explain_topic(
                        topic, level
                    )

                    direct_answer = explain_topic_direct(
                        topic, level
                    )

                st.session_state.result = {
                    "mode": mode,
                    "langchain": langchain_answer,
                    "direct": direct_answer,
                }

        except Exception as error:
            st.error(
                "Unable to generate an explanation. "
                "Check your API key, model access, and internet "
                "connection, then try again."
            )

            with st.expander("Technical error details"):
                st.code(str(error))


# Display generated output
if st.session_state.result:

    st.divider()
    st.subheader("📚 Generated Explanation")

    result = st.session_state.result

    if result["mode"] == "Compare Both":

        tab1, tab2 = st.tabs([
            "LangChain Response",
            "Direct API Response",
        ])

        with tab1:
            st.markdown(result["langchain"])

        with tab2:
            st.markdown(result["direct"])

        st.info(
            "Both implementations use the same prompt. "
            "Compare their responses, code structure, "
            "and maintainability."
        )

    else:
        st.markdown(result["answer"])

        st.download_button(
            "Download Explanation",
            data=result["answer"],
            file_name="topic_explanation.md",
            mime="text/markdown",
        )


# Footer
st.divider()
st.caption(
    "Day 18 — AI Engineering | "
    "Built using Python, Streamlit, LangChain and Gemini"
)
