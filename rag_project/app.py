import os
from dotenv import load_dotenv
import streamlit as st
from config import config
from rag.vectorstore import search_faiss, safe_load_faiss
from rag.embedder import embed_query
from rag.llm import safe_generate
from rag.prompt import build_prompt

# --- LOAD ENVIRONMENT ---
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")
print("API KEY LOADED:", API_KEY[:5] if API_KEY else "NOT FOUND")

if not API_KEY:
    raise ValueError("GOOGLE_API_KEY missing. Check .env file")

# --- APP SETUP ---
st.set_page_config(
    page_title="Study Assistant Pro", 
    layout="centered", 
    page_icon="📚",
    initial_sidebar_state="expanded"
)

# --- MODERN UI STYLING ---
st.markdown("""
    <style>
    /* Main Layout */
    .block-container {
        max-width: 850px !important;
        padding-top: 3rem !important;
        padding-bottom: 3rem !important;
        padding-left: 1.5rem !important;
        padding-right: 1.5rem !important;
    }
    
    /* Typography & Headers */
    h1 {
        font-weight: 800 !important;
        color: #1E1E1E;
        margin-bottom: 0.2rem !important;
        letter-spacing: -0.5px;
    }
    .subtitle {
        color: #64748b;
        font-size: 1.15rem;
        margin-bottom: 2.5rem;
        font-weight: 400;
    }
    
    /* Response Box Design */
    .stMarkdown div p {
        line-height: 1.75 !important;
        font-size: 1.05rem !important;
    }
    
    /* Custom container for the answer */
    .answer-card {
        padding: 24px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        background-color: #ffffff;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        margin-top: 15px;
        margin-bottom: 25px;
    }
    
    /* Input Field Styling */
    .stTextInput > div > div > input {
        border-radius: 10px !important;
        padding: 12px 16px !important;
        border: 1px solid #cbd5e1 !important;
        transition: all 0.2s ease;
    }
    .stTextInput > div > div > input:focus {
        border-color: #3b82f6 !important;
        box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.1) !important;
    }
    
    /* Button Styling */
    .stButton > button {
        border-radius: 10px !important;
        font-weight: 600 !important;
        padding: 0.5rem 2rem !important;
        transition: all 0.2s ease !important;
    }
    
    /* Sidebar Cleanup */
    [data-testid="stSidebar"] {
        background-color: #f8fafc;
        border-right: 1px solid #f1f5f9;
    }
    .sidebar-label {
        font-size: 0.85rem;
        color: #64748b;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 8px;
    }
    
    /* Scroll & Responsiveness */
    html {
        scroll-behavior: smooth;
    }
    
    @media (max-width: 640px) {
        .block-container {
            padding-top: 1.5rem !important;
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }
        h1 {
            font-size: 2rem !important;
        }
    }
    </style>
    """, unsafe_allow_html=True)

@st.cache_resource
def get_cached_index():
    """Loads the FAISS index once and keeps it in memory."""
    try:
        return safe_load_faiss()
    except Exception:
        return None, None

# --- SIDEBAR ---
with st.sidebar:
    st.markdown("### 🖥️ System Status")
    st.markdown("---")
    
    api_ready = bool(API_KEY)
    if api_ready:
        st.success("✅ Gemini API Ready")
    else:
        st.error("❌ API Key Missing")
    
    index_exists = os.path.exists(os.path.join(config.VECTOR_STORE_PATH, "index.faiss"))
    if index_exists:
        st.success("✅ Knowledge Base Ready")
    else:
        st.warning("⚠️ Database Not Found")
        st.info("Run `python main.py` to index notes.")
    
    st.markdown("---")
    st.markdown("<div class='sidebar-label'>Application Details</div>", unsafe_allow_html=True)
    st.caption("Version: 3.0.0 Professional")
    st.caption("Specialization: OS, DBMS, Networking")

# --- MAIN CONTENT AREA ---
# Header Section
st.title("📚 AI Study Assistant")
st.markdown("<p class='subtitle'>Your professional companion for Computer Science mastery.</p>", unsafe_allow_html=True)

# Question Input Section
with st.container():
    query = st.text_input(
        "Ask a question about your study notes:",
        placeholder="e.g. Explain the difference between ACID properties and CAP theorem...",
        label_visibility="visible"
    )
    
    # Action Row
    col1, col2 = st.columns([1, 4])
    with col1:
        # Button is disabled if query is empty or dependencies missing (handled in logic)
        submit_btn = st.button("Generate", type="primary", use_container_width=True)

# Processing and Output Section
if submit_btn:
    if not query.strip():
        st.warning("Please enter a question to continue.")
    elif not api_ready:
        st.error("The Gemini API is not configured. Please check your `.env` file.")
    elif not index_exists:
        st.error("Knowledge base is empty. Please run the indexing script first.")
    else:
        with st.spinner("Assistant is thinking..."):
            try:
                # 1. Retrieval
                query_vector = embed_query(query)
                relevant_chunks = search_faiss(query_vector, top_k=config.TOP_K)
                
                if not relevant_chunks:
                    st.warning("I couldn't find any information matching that in your notes.")
                else:
                    # 2. Generation
                    final_prompt = build_prompt(relevant_chunks, query)
                    response = safe_generate(final_prompt).strip()
                    
                    # 3. Response Display
                    st.markdown("### ✍️ Generated Answer")
                    # Using a container with border for the professional look
                    with st.container(border=True):
                        st.markdown(response)
                    
                    # 4. Source Transparency
                    st.markdown("---")
                    st.markdown("#### 📖 Source Material Used")
                    for i, chunk in enumerate(relevant_chunks):
                        with st.expander(f"Reference Segment {i+1}"):
                            st.write(chunk)
                            
            except Exception as e:
                st.error(f"An error occurred while generating your response: {str(e)}")

# Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #94a3b8; font-size: 0.85rem;">
        Advanced RAG System &middot; Precision Study Aid &middot; 2026
    </div>
""", unsafe_allow_html=True)

print("UI FULLY RESPONSIVE AND PROFESSIONAL — NO BREAKAGE")
