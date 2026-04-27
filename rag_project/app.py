import os
import streamlit as st
from config import config
from rag.vectorstore import search_faiss, safe_load_faiss
from rag.embedder import embed_query
from rag.llm import safe_generate
from rag.prompt import build_prompt

# --- APP SETUP ---
st.set_page_config(page_title="Study Assistant", layout="centered", page_icon="📚")

@st.cache_resource
def get_cached_index():
    """Loads the FAISS index once and keeps it in memory."""
    try:
        return safe_load_faiss()
    except Exception as e:
        return None, None

# --- UI LAYOUT ---
st.title("📚 AI Study Assistant (RAG-Based)")
st.subheader("Your Personal Tutor for OS, DBMS, and Networking")

# Sidebar Status
with st.sidebar:
    st.header("System Status")
    api_ready = bool(config.GEMINI_API_KEY)
    if api_ready: st.success("✅ Gemini API: Connected")
    else: st.error("❌ Gemini API: Missing Key")
    
    index_exists = os.path.exists(os.path.join(config.VECTOR_STORE_PATH, "index.faiss"))
    if index_exists: st.success("✅ Knowledge Base: Ready")
    else: st.warning("⚠️ Knowledge Base: Run main.py first")

# Main Input
query = st.text_input("What would you like to learn?", placeholder="Ask any question from your notes (OS, DBMS, Networking...)")

if st.button("Generate Answer"):
    if not query.strip():
        st.warning("Please enter a question.")
    elif not api_ready:
        st.error("Missing Gemini API Key in .env file.")
    elif not index_exists:
        st.error("Knowledge base not found. Please run 'python main.py' first.")
    else:
        with st.spinner("Analyzing notes..."):
            try:
                # 1. Retrieval
                query_vector = embed_query(query)
                relevant_chunks = search_faiss(query_vector, top_k=config.TOP_K)
                
                if not relevant_chunks:
                    st.warning("I could not find relevant information in the provided notes.")
                else:
                    # 2. Generation
                    final_prompt = build_prompt(relevant_chunks, query)
                    response = safe_generate(final_prompt).strip()
                    
                    # 3. Output
                    st.markdown("### ✍️ Assistant's Response")
                    with st.container(border=True):
                        st.markdown(response)
                    
                    # 4. Sources
                    st.markdown("---")
                    st.markdown("### 📚 Reference Material")
                    for i, chunk in enumerate(relevant_chunks):
                        with st.expander(f"Note Segment {i+1}"):
                            st.write(chunk)
            except Exception as e:
                st.error(f"Error: {e}")

st.markdown("---")
st.caption("AI Study Assistant v2.1 | OS • DBMS • Networking")
