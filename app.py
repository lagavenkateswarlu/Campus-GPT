
import os
import tempfile
from pathlib import Path

import streamlit as st

from src.config import DATA_DIR, TOP_K
from src.guardrails import validate_question, validate_pdf
from src.ingestion import load_pdfs, clean_documents, split_documents
from src.vectorstore import build_vectorstore
from src.retrieval import retrieve_documents
from src.rag import answer_question


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CampusGPT | Palle Technology",
    page_icon="🎓",
    layout="wide"
)


# ==========================================
# PREMIUM UI DESIGN
# ==========================================

st.markdown("""
<style>

/* MAIN APPLICATION */

.stApp {
    background: #f5f7fc;
    color: #172033;
}

.block-container {
    max-width: 1350px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* REMOVE TOP HEADER SPACE */

header[data-testid="stHeader"] {
    background: transparent;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101a35 0%, #17264a 100%);
    border-right: 1px solid rgba(255,255,255,0.08);
}

section[data-testid="stSidebar"] * {
    color: #f8fafc;
}

section[data-testid="stSidebar"] .stCaption {
    color: #aab7d2 !important;
}

/* SIDEBAR BRAND */

.cg-brand {
    padding: 18px 12px 24px 12px;
    margin-bottom: 20px;
    border-bottom: 1px solid rgba(255,255,255,0.13);
}

.cg-brand h1 {
    font-size: 27px;
    font-weight: 800;
    color: #ffffff;
    margin: 0;
    letter-spacing: -1px;
}

.cg-brand p {
    color: #aab7d2;
    font-size: 13px;
    margin-top: 7px;
}

/* SIDEBAR BUTTONS */

section[data-testid="stSidebar"] .stButton button {
    width: 100%;
    border-radius: 10px;
    border: 1px solid rgba(255,255,255,0.2);
    background: rgba(255,255,255,0.08);
    color: white;
    min-height: 43px;
    font-weight: 600;
    transition: all 0.25s ease;
}

section[data-testid="stSidebar"] .stButton button:hover {
    background: #635bff;
    border-color: #817bff;
    color: white;
}

/* SIDEBAR FILE UPLOADER */

section[data-testid="stSidebar"] [data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.06);
    border: 1px dashed rgba(255,255,255,0.3);
    border-radius: 12px;
    padding: 10px;
}

/* SIDEBAR SECTION HEADING */

.cg-sidebar-heading {
    color: #ffffff;
    font-size: 16px;
    font-weight: 700;
    margin: 22px 0 10px 0;
}

/* PROJECT BRAND CARD */

.cg-project {
    background: linear-gradient(135deg, #635bff, #3182ce);
    border-radius: 12px;
    padding: 15px;
    margin-top: 18px;
    box-shadow: 0 8px 22px rgba(0,0,0,0.18);
}

.cg-project small {
    color: #e0e7ff;
    font-size: 11px;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.cg-project h3 {
    color: white;
    font-size: 18px;
    margin: 5px 0;
}

.cg-project p {
    color: #e7eaff;
    font-size: 12px;
    margin: 0;
}

/* HERO SECTION */

.cg-hero {
    background: linear-gradient(120deg, #111d40, #3432a8, #635bff);
    padding: 35px;
    border-radius: 20px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 12px 35px rgba(66, 70, 180, 0.18);
}

.cg-hero h1 {
    font-size: 34px;
    color: white;
    font-weight: 800;
    margin-bottom: 8px;
}

.cg-hero p {
    color: #e1e5ff;
    font-size: 15px;
    margin-bottom: 0;
}

/* FEATURE CARDS */

.cg-card {
    background: white;
    border: 1px solid #e7eaf2;
    border-radius: 16px;
    padding: 22px;
    min-height: 145px;
    box-shadow: 0 5px 18px rgba(20, 30, 60, 0.04);
    transition: all 0.25s ease;
}

.cg-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 28px rgba(20, 30, 60, 0.09);
    border-color: #b9b5ff;
}

.cg-card h4 {
    color: #252b48;
    font-size: 16px;
    margin-bottom: 9px;
}

.cg-card p {
    color: #737c91;
    font-size: 13px;
    line-height: 1.6;
}

/* KNOWLEDGE BASE STATUS */

.cg-status {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.14);
    border-radius: 10px;
    padding: 12px;
    margin-top: 15px;
    color: #e2e8f0;
    font-size: 12px;
    line-height: 1.7;
}

/* CHAT MESSAGES */

[data-testid="stChatMessage"] {
    background: white;
    border: 1px solid #e9ebf2;
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 12px;
    box-shadow: 0 4px 15px rgba(20, 30, 60, 0.035);
}

/* CHAT INPUT */

[data-testid="stChatInput"] {
    border-radius: 14px;
}

[data-testid="stChatInput"] textarea {
    background: white;
    border-radius: 12px;
}

/* GENERAL BUTTONS */

.stButton button {
    border-radius: 10px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.stButton button:hover {
    border-color: #635bff;
    color: #635bff;
}

/* SOURCE EXPANDER */

[data-testid="stExpander"] {
    background: white;
    border: 1px solid #e5e7f0;
    border-radius: 12px;
    overflow: hidden;
}

.cg-source {
    background: #f5f5ff;
    border-left: 4px solid #635bff;
    border-radius: 8px;
    padding: 12px;
    margin: 10px 0;
}

.cg-source-title {
    color: #3432a8;
    font-weight: 700;
    font-size: 13px;
}

.cg-source-text {
    color: #596276;
    font-size: 13px;
    line-height: 1.6;
}

/* DIVIDER */

hr {
    border-color: rgba(150,160,180,0.25);
}

/* SUCCESS MESSAGE */

[data-testid="stAlert"] {
    border-radius: 10px;
}

/* RESPONSIVE */

@media (max-width: 768px) {

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .cg-hero {
        padding: 23px;
    }

    .cg-hero h1 {
        font-size: 26px;
    }

    .cg-card {
        min-height: 120px;
    }

}

</style>
""", unsafe_allow_html=True)


# ==========================================
# API KEY
# ==========================================

def get_api_key():
    try:
        return st.secrets.get(
            "GROQ_API_KEY",
            os.getenv("GROQ_API_KEY", "")
        )
    except Exception:
        return os.getenv("GROQ_API_KEY", "")


# ==========================================
# DOCUMENT PROCESSING
# ==========================================

def process_paths(paths):

    docs = clean_documents(load_pdfs(paths))

    chunks = split_documents(docs)

    return (
        build_vectorstore(chunks),
        len(docs),
        len(chunks)
    )


# ==========================================
# SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []


if "vectorstore" not in st.session_state:

    default = list(DATA_DIR.glob("*.pdf"))

    if default:

        (
            st.session_state.vectorstore,
            st.session_state.pages,
            st.session_state.chunks
        ) = process_paths(default)

    else:

        st.session_state.vectorstore = None
        st.session_state.pages = 0
        st.session_state.chunks = 0


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
    <div class="cg-brand">
        <h1>🎓 CampusGPT</h1>
        <p>Intelligent Campus Knowledge Assistant</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("＋  New Chat", use_container_width=True):

        st.session_state.messages = []

        st.rerun()

    st.markdown(
        '<div class="cg-sidebar-heading">📚 Knowledge Base</div>',
        unsafe_allow_html=True
    )

    uploads = st.file_uploader(
        "Upload campus PDFs",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button(
        "⚡ Process Documents",
        use_container_width=True,
        disabled=not uploads
    ):

        paths = []

        with tempfile.TemporaryDirectory() as td:

            for f in uploads:

                ok, msg = validate_pdf(f)

                if not ok:

                    st.error(msg)

                    continue

                p = Path(td) / f.name

                p.write_bytes(f.getvalue())

                paths.append(p)

            if paths:

                with st.spinner(
                    "Loading → cleaning → chunking → embedding → indexing..."
                ):

                    (
                        st.session_state.vectorstore,
                        st.session_state.pages,
                        st.session_state.chunks
                    ) = process_paths(paths)

                st.success(
                    f"Ready: {st.session_state.pages} pages, "
                    f"{st.session_state.chunks} chunks"
                )

    st.divider()

    st.markdown(
        f"""
        <div class="cg-status">
            <b>📊 Knowledge Base Status</b><br><br>
            Pages: {st.session_state.pages}<br>
            Chunks: {st.session_state.chunks}
        </div>
        """,
        unsafe_allow_html=True
    )

    # UPDATED PROJECT NAME

    st.markdown("""
    <div class="cg-project">
        <small>Developed / Project 01</small>
        <h3>🚀 Palle Technology</h3>
        <p>AI-powered campus assistant using RAG</p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# HOME SCREEN
# ==========================================

if not st.session_state.messages:

    st.markdown("""
    <div class="cg-hero">
        <h1>👋 Hi! I'm CampusGPT</h1>
        <p>
            Your intelligent campus assistant.
            Ask questions and get grounded answers
            directly from your campus documents.
        </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    cards = [
        (
            "📘 Academics",
            "Ask about regulations, exams and curriculum."
        ),
        (
            "💼 Placements",
            "Explore eligibility, policies and procedures."
        ),
        (
            "🏫 Campus Info",
            "Find student services and facilities."
        ),
        (
            "🔎 Sources",
            "Verify answers against source documents."
        )
    ]

    for col, (heading, description) in zip(
        [c1, c2, c3, c4],
        cards
    ):

        with col:

            st.markdown(
                f"""
                <div class="cg-card">
                    <h4>{heading}</h4>
                    <p>{description}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.write("")

    st.caption(
        "💡 Try: What is the minimum attendance requirement? "
        "What are the placement eligibility rules?"
    )


# ==========================================
# DISPLAY CHAT HISTORY
# ==========================================

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        st.markdown(msg["content"])

        if msg.get("sources"):

            with st.expander("📚 Sources & Retrieved Context"):

                seen = set()

                for s in msg["sources"]:

                    key = (s["source"], s["page"])

                    if key in seen:
                        continue

                    seen.add(key)

                    st.markdown(
                        f"""
                        <div class="cg-source">
                            <div class="cg-source-title">
                                📄 {s['source']} · Page {s['page']}
                                · Relevance {s['score']:.2f}
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.caption(
                        s["text"][:800]
                        + ("…" if len(s["text"]) > 800 else "")
                    )


# ==========================================
# USER QUESTION
# ==========================================

question = st.chat_input(
    "Ask anything about your campus documents..."
)


if question:

    ok, msg = validate_question(question)

    if not ok:

        st.warning(msg)

        st.stop()

    if st.session_state.vectorstore is None:

        st.error("Please process at least one PDF first.")

        st.stop()

    api_key = get_api_key()

    if not api_key:

        st.error(
            "Add GROQ_API_KEY to .env locally or "
            "Streamlit Secrets when deployed."
        )

        st.stop()

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):

        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("🔍 Searching campus knowledge..."):

            retrieved = retrieve_documents(
                st.session_state.vectorstore,
                question,
                k=TOP_K
            )

            result = answer_question(
                question,
                retrieved,
                st.session_state.messages[:-1],
                api_key
            )

            answer, sources = (
                result
                if isinstance(result, tuple)
                else (result, [])
            )

        st.markdown(answer)

        with st.expander("📚 Sources & Retrieved Context"):

            seen = set()

            for s in sources:

                key = (s["source"], s["page"])

                if key in seen:
                    continue

                seen.add(key)

                st.markdown(
                    f"""
                    <div class="cg-source">
                        <div class="cg-source-title">
                            📄 {s['source']} · Page {s['page']}
                            · Relevance {s['score']:.2f}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.caption(
                    s["text"][:800]
                    + ("…" if len(s["text"]) > 800 else "")
                )

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources
    })
