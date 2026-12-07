
import streamlit as st

st.set_page_config(
    page_title="AI Translation Assistant",
    page_icon="🌐",
    layout="wide",
)

st.title("AI Translation Assistant")
st.write(
    "Translate documents with AI and maintain consistent terminology."
)

st.info("Project setup is complete. Translation features are coming next.")

st.subheader("Translation Settings")

source_language = st.selectbox(
    "Source language",
    ["English", "Persian"],
)

target_language = st.selectbox(
    "Target language",
    ["Persian", "English"],
    index=0 if source_language == "English" else 1,
)

if source_language == target_language:
    st.warning("Please select two different languages.")
else:
    st.success(f"Translation direction: {source_language} → {target_language}")

st.text_area(
    "Text to translate",
    placeholder="Enter your text here...",
    height=180,
)

uploaded_file = st.file_uploader(
    "Upload a reference document",
    type=["pdf", "docx", "txt"],
)

if uploaded_file:
    st.write(f"Selected file: {uploaded_file.name}")
