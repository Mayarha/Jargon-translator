import streamlit as st
from translator import translate_jargon

st.set_page_config(page_title="Jargon Translator", layout="wide")
st.title("Technical Jargon Translator")

# --- Sidebar Controls ---
st.sidebar.header("Model Parameters")

audience = st.sidebar.selectbox(
    "Target Audience",
    ["Non-Technical Stakeholder", "10-Year-Old", "Junior Developer", "Sci-Fi Fan"]
)

max_tokens = st.sidebar.slider(
    "Max Tokens (Response Length)", 
    min_value=30, 
    max_value=300, 
    value=120
)

# --- Main Input ---
jargon = st.text_input(
    "Enter a technical term or concept:", 
    placeholder="e.g., Kubernetes, Vector Embeddings, API Rate Limiting"
)

if st.button("Translate") and jargon:
    col1, col2 = st.columns(2)
    comparisons = [
        (col1, 0.1, "Low Temp (0.1) - Literal & Predictable"),
        (col2, 0.9, "High Temp (0.9) - Creative & Analogy-Driven")
    ]

    for col, temp, label in comparisons:
        with col:
            st.subheader(label)
            with st.spinner("Generating..."):
                try:
                    result = translate_jargon(
                        term=jargon,
                        audience=audience,
                        temperature=temp,
                        max_tokens=max_tokens
                    )
                    st.info(result)
                except Exception as e:
                    st.error(f"API Error: {e}")
