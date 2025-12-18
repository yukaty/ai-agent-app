import os
import streamlit as st
from dotenv import load_dotenv

# Override default dotenv location to the project root (Dev environment)
load_dotenv(override=True)

api_key = os.environ.get("OPENAI_API_KEY")

if not api_key:
    st.error("OPENAI_API_KEY is not set")
else:
    st.success("OPENAI_API_KEY is set")

st.title("AI agent App")
st.write("Streamlit is running successfully!")
