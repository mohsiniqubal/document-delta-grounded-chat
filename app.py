import os
from tempfile import NamedTemporaryFile
from collections import Counter

import pandas as pd
import streamlit as st

from src.ingest.pdf_native import PDFNativeAdapter
from src.delta.engine import DeltaEngine
from src.delta.report import DeltaReport
from src.chat.answer import GroundedChat

# ============================================================
# Page Configuration
# ============================================================

st.set_page_config(
    page_title="Document Delta & Grounded Chat",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# Custom CSS
# ============================================================

st.markdown("""
<style>

#MainMenu{
visibility:hidden;
}

footer{
visibility:hidden;
}

header{
visibility:hidden;
}

.block-container{
padding-top:2rem;
padding-bottom:2rem;
}

.metric-box{
background:#F8F9FA;
padding:15px;
border-radius:10px;
border:1px solid #E5E7EB;
text-align:center;
}

.upload-box{
border:1px dashed #BBBBBB;
padding:15px;
border-radius:10px;
}

.stButton>button{
width:100%;
height:45px;
font-size:16px;
font-weight:600;
border-radius:8px;
}

</style>
""", unsafe_allow_html=True)

# ============================================================
# Session State
# ============================================================

if "changes" not in st.session_state:
    st.session_state.changes = []

if "summary" not in st.session_state:
    st.session_state.summary = {}

if "chat" not in st.session_state:
    st.session_state.chat = None

if "docA" not in st.session_state:
    st.session_state.docA = None

if "docB" not in st.session_state:
    st.session_state.docB = None

if "messages" not in st.session_state:
    st.session_state.messages = []

# ============================================================
# Helper Functions
# ============================================================

def save_uploaded_pdf(upload):

    temp = NamedTemporaryFile(delete=False, suffix=".pdf")

    temp.write(upload.read())

    temp.close()

    return temp.name


def build_summary(changes):

    counter = Counter(change["type"] for change in changes)

    return {

        "total": len(changes),
        "added": counter.get("added", 0),
        "removed": counter.get("removed", 0),
        "modified": counter.get("modified", 0)

    }


def build_dataframe(changes):

    rows = []

    for item in changes:

        if item["type"] == "modified":

            txt = f"{item['old_text']}  ➜  {item['new_text']}"

        else:

            txt = item["text"]

        rows.append({

            "Page": item["page"],
            "Type": item["type"].title(),
            "Confidence": round(item["confidence"],2),
            "Text": txt

        })

    return pd.DataFrame(rows)

# ============================================================
# Header
# ============================================================

st.title("Document Delta & Grounded Chat")

st.write(
    "Compare two engineering drawing revisions, "
    "generate delta reports and ask grounded questions."
)

st.divider()

# ============================================================
# Sidebar
# ============================================================

with st.sidebar:

    st.header("Upload Documents")

    revision_a = st.file_uploader(
        "Revision A PDF",
        type=["pdf"],
        key="revision_a"
    )

    revision_b = st.file_uploader(
        "Revision B PDF",
        type=["pdf"],
        key="revision_b"
    )

    compare = st.button(
        "Compare Documents",
        use_container_width=True
    )

    st.divider()

    st.info(
        "Upload two engineering drawing revisions "
        "and click **Compare Documents**."
    )

# ============================================================
# Compare Documents
# ============================================================

if compare:

    if revision_a is None or revision_b is None:

        st.warning("Please upload both PDF files.")

    else:

        with st.spinner("Parsing documents..."):

            try:

                # Save uploaded PDFs

                pathA = save_uploaded_pdf(revision_a)
                pathB = save_uploaded_pdf(revision_b)

                # --------------------------
                # Parse PDFs
                # --------------------------

                parser = PDFNativeAdapter()

                docA = parser.parse(pathA, "Revision_A")
                docB = parser.parse(pathB, "Revision_B")

                st.session_state.docA = docA
                st.session_state.docB = docB

                # --------------------------
                # Compare
                # --------------------------

                engine = DeltaEngine()

                changes = engine.compare(docA, docB)

                st.session_state.changes = changes

                st.session_state.summary = build_summary(changes)

                # --------------------------
                # Generate Reports
                # --------------------------

                report = DeltaReport()

                report.generate(changes)

                # --------------------------
                # Initialize Chat
                # --------------------------

                chat = GroundedChat()

                chat.load_documents(docA, docB)

                chat.load_delta(
                    "data/outputs/delta_report.json"
                )

                st.session_state.chat = chat

                st.success("Comparison completed successfully.")

            except Exception as e:

                st.error("Comparison failed.")

                st.exception(e)

# ============================================================
# If No Results Yet
# ============================================================

if not st.session_state.changes:

    st.info(
        "Upload two PDF revisions from the sidebar "
        "and click **Compare Documents**."
    )

# ============================================================
# Dashboard
# ============================================================

if st.session_state.changes:

    summary = st.session_state.summary

    st.markdown("## Delta Summary")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Total Changes",
            value=summary["total"]
        )

    with col2:
        st.metric(
            label="Added",
            value=summary["added"]
        )

    with col3:
        st.metric(
            label="Removed",
            value=summary["removed"]
        )

    with col4:
        st.metric(
            label="Modified",
            value=summary["modified"]
        )

    st.divider()

    # ========================================================
    # Change Viewer
    # ========================================================

    st.markdown("## Detected Changes")

    df = build_dataframe(st.session_state.changes)

    left, right = st.columns([1, 3])

    with left:

        change_filter = st.selectbox(
            "Filter",
            [
                "All",
                "Added",
                "Removed",
                "Modified"
            ]
        )

    with right:

        keyword = st.text_input(
            "Search",
            placeholder="Search text..."
        )

    if change_filter != "All":

        df = df[df["Type"] == change_filter]

    if keyword:

        df = df[
            df["Text"].str.contains(
                keyword,
                case=False,
                na=False
            )
        ]

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        height=420
    )

    st.divider()

    # ========================================================
    # Expandable Details
    # ========================================================

    st.markdown("## Detailed Changes")

    for i, change in enumerate(st.session_state.changes, start=1):

        title = (
            f"{i}. "
            f"{change['type'].upper()} "
            f"(Page {change['page']})"
        )

        with st.expander(title):

            st.write(
                f"**Confidence:** "
                f"{change['confidence']:.2f}"
            )

            if change["type"] == "modified":

                st.markdown("### Previous Text")

                st.code(
                    change["old_text"],
                    language="text"
                )

                st.markdown("### Updated Text")

                st.code(
                    change["new_text"],
                    language="text"
                )

            else:

                st.markdown("### Text")

                st.code(
                    change["text"],
                    language="text"
                )

# ============================================================
# Download Reports
# ============================================================

if st.session_state.changes:

    st.markdown("## Download Reports")

    md_file = "data/outputs/delta_report.md"
    json_file = "data/outputs/delta_report.json"

    col1, col2 = st.columns(2)

    with col1:

        if os.path.exists(md_file):

            with open(md_file, "rb") as f:

                st.download_button(
                    label="Download Markdown Report",
                    data=f,
                    file_name="delta_report.md",
                    mime="text/markdown",
                    use_container_width=True
                )

    with col2:

        if os.path.exists(json_file):

            with open(json_file, "rb") as f:

                st.download_button(
                    label="Download JSON Report",
                    data=f,
                    file_name="delta_report.json",
                    mime="application/json",
                    use_container_width=True
                )

    st.divider()

# ============================================================
# Grounded Chat
# ============================================================

st.markdown("## Grounded Chat")

st.caption(
    "Ask questions about the uploaded documents or the detected changes."
)

if st.session_state.chat is None:

    st.info(
        "Compare the documents first to enable Grounded Chat."
    )

else:

    # Display previous conversation
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    prompt = st.chat_input(
        "Ask a question..."
    )

    if prompt:

        # Save user message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.spinner("Searching documents..."):

            try:

                answer = st.session_state.chat.ask(prompt)

            except Exception as e:

                answer = f"Error: {str(e)}"

        # Save assistant response
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        with st.chat_message("assistant"):
            st.markdown(answer)

# ============================================================
# Sidebar Information
# ============================================================

with st.sidebar:

    st.divider()

    st.subheader("Features")

    st.markdown("""
- Native PDF Parsing
- Delta Detection
- Summary Dashboard
- Interactive Change Viewer
- Markdown Report
- JSON Report
- Grounded Chat
""")

    st.divider()

    st.success("Application Ready")

# ============================================================
# Footer
# ============================================================

st.divider()

footer_left, footer_right = st.columns([3, 1])

with footer_left:

    st.caption(
        "Document Delta & Grounded Chat • Applied AI Engineer Assignment"
    )

with footer_right:

    st.caption("Built with Streamlit by Mohsin ")