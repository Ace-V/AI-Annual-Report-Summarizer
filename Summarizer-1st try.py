import streamlit as st
import PyPDF2
import requests
import textwrap

# --- Configuration ---
SECTION_KEYWORDS = {
    " Financial Statements": ["balance sheet", "income statement", "cash flow", "revenue", "expenses"],
    " Risk Factors": ["risk", "uncertainty", "exposure", "vulnerabilities"],
    " Management Discussion": ["management discussion", "md&a", "strategic", "performance review"],
    " Business Overview": ["business overview", "company profile", "what we do"],
    " Future Outlook": ["future", "outlook", "forecast", "expectation"]
}

MAX_CHUNK_LENGTH = 800  # Characters per chunk

# --- Hugging Face Summarization Function ---
def summarize_chunk(chunk, api_url, api_key):
    if not chunk.strip():
        return "❌ Skipped empty chunk"
    headers = {"Authorization": f"Bearer {api_key}"}
    payload = {"inputs": chunk}

    response = requests.post(api_url, headers=headers, json=payload)
    if response.status_code != 200:
        return f"❌ Error: {response.status_code} - {response.text}"

    result = response.json()
    return result[0].get('summary_text', 'No summary') if isinstance(result, list) else result.get('summary_text', 'No summary')

# --- PDF Text Extraction ---
def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = "\n".join(page.extract_text() for page in reader.pages if page.extract_text())
    return text

# --- Chunking ---
def chunk_text(text, max_length=MAX_CHUNK_LENGTH):
    return [chunk for chunk in textwrap.wrap(text, max_length) if chunk.strip()]

# --- Section Filter ---
def filter_chunks_by_keywords(chunks, keywords):
    filtered = []
    for chunk in chunks:
        lower_chunk = chunk.lower()
        if any(keyword in lower_chunk for keyword in keywords):
            filtered.append(chunk)
    return filtered

# --- Streamlit UI ---
st.set_page_config(page_title="Annual Report Summarizer")
st.title("📄 Annual Report Summarizer with Hugging Face")

uploaded_file = st.file_uploader("Upload Annual Report PDF", type=["pdf"])
api_key = st.text_input("🔑 Enter your Hugging Face API Key", type="password")
api_url = st.text_input("🔗 Hugging Face Model API URL", placeholder="https://api-inference.huggingface.co/models/your-model")

st.markdown("---")
st.subheader("🎯 Choose Sections to Prioritize")
selected_sections = st.multiselect("Pick the sections you'd like to summarize:", list(SECTION_KEYWORDS.keys()))

if uploaded_file and api_key and api_url and selected_sections:
    with st.spinner("Extracting text from PDF..."):
        full_text = extract_text_from_pdf(uploaded_file)
        chunks = chunk_text(full_text)

    summaries = {}
    for section in selected_sections:
        keywords = SECTION_KEYWORDS[section]
        st.write(f"🔍 Filtering chunks for **{section}**...")
        section_chunks = filter_chunks_by_keywords(chunks, keywords)[:10]  # limit to 10 chunks/section

        section_summaries = []
        for i, chunk in enumerate(section_chunks):
            st.write(f"🧠 Summarizing chunk {i+1}/{len(section_chunks)} for {section}...")
            summary = summarize_chunk(chunk, api_url, api_key)
            section_summaries.append(f"- {summary}")

        summaries[section] = section_summaries

    st.markdown("---")
    st.header("📌 Summarized Insights")
    for section, bullet_points in summaries.items():
        st.subheader(section)
        st.markdown("\n".join(bullet_points))

elif uploaded_file and (not selected_sections):
    st.warning("Please select at least one section to summarize.")
elif not uploaded_file:
    st.info("Upload a PDF to get started.")
