# Document Delta & Grounded Chat

An AI-powered application that compares engineering document revisions, detects meaningful changes, generates structured delta reports, and provides a grounded chat interface for querying document content.

Developed as part of an **Applied AI Engineer Take-Home Assignment**.

---

# Features

- Native PDF ingestion
- Canonical document representation
- Delta detection engine
- Added / Removed / Modified change detection
- Markdown report generation
- JSON report generation
- Grounded Chat with citations
- Semantic document retrieval
- Swappable LLM provider (Gemini/OpenAI)
- Streamlit Web Interface
- Structured project architecture

---

# Project Structure

```
document-delta-grounded-chat/
│
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── data/
│   ├── samples/
│   ├── outputs/
│   │   ├── delta_report.json
│   │   └── delta_report.md
│   └── ground_truth.json
│
├── logs/
│   └── app.log
│
├── src/
│   ├── canonical/
│   ├── ingest/
│   ├── delta/
│   ├── chat/
│   ├── eval/
│   ├── observability/
│   └── utils/
│
└── tests/
```

---

# System Architecture

```
Engineering PDFs
        │
        ▼
PDF Parser
        │
        ▼
Canonical Document Model
        │
        ▼
Delta Alignment Engine
        │
        ▼
Delta Detection
        │
        ▼
Markdown / JSON Report
        │
        ▼
Grounded Chat
        │
        ▼
Gemini / OpenAI
```

---

# Workflow

1. Upload Revision A and Revision B PDFs.
2. Parse document contents.
3. Convert both documents into a canonical representation.
4. Align document elements.
5. Detect Added, Removed and Modified content.
6. Generate Markdown and JSON reports.
7. Index documents for semantic retrieval.
8. Ask questions using the Grounded Chat interface.

---

# Technologies Used

- Python 3.11+
- Streamlit
- PyMuPDF
- pytesseract
- Pillow
- Sentence Transformers
- NumPy
- Google Gemini API
- OpenAI API (optional)
- python-dotenv

---

# Installation

Clone the repository

```bash
git clone https://github.com/mohsiniqubal/document-delta-grounded-chat.git

cd document-delta-grounded-chat
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file.

For Gemini:

```text
LLM_PROVIDER=gemini
GEMINI_API_KEY=YOUR_API_KEY
```

For OpenAI:

```text
LLM_PROVIDER=openai
OPENAI_API_KEY=YOUR_API_KEY
```

Never commit your `.env` file.

---

# Running the Application

Start the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser.

---

# Using the Application

1. Upload Revision A PDF.
2. Upload Revision B PDF.
3. Click **Compare Documents**.
4. Review the generated Markdown and JSON reports.
5. Ask questions using the Grounded Chat.

Example Questions

```
What changed in Revision B?

Summarize all modifications.

What components were added?

What was removed?

Compare Revision A and Revision B.

Which pages contain changes?
```

---

# Generated Outputs

The application generates

```
data/outputs/delta_report.json

data/outputs/delta_report.md
```

---

# Grounded Chat

The Grounded Chat retrieves relevant document content before sending it to the LLM.

It answers questions using:

- Revision A
- Revision B
- Delta Report

Responses are grounded in retrieved content and include page references where available.

---

# Evaluation

The project includes an evaluation framework.

Run

```bash
python -m src.eval.run_eval
```

Metrics

- Precision
- Recall
- F1 Score

---

# Logging

Application logs are stored in

```
logs/app.log
```

---

# Design Decisions

- Modular architecture for easier maintenance.
- Canonical representation separates ingestion from downstream processing.
- Deterministic delta detection for document comparison.
- Semantic retrieval improves grounded question answering.
- Provider-agnostic LLM interface supports Gemini and OpenAI.
- Streamlit enables rapid interactive deployment.

---

# Trade-offs

To keep the project focused within the assignment scope:

- Prioritized native PDF support.
- Implemented OCR support for scanned PDFs where applicable.
- Focused on text-based delta detection.
- Used lightweight sentence embeddings for efficient retrieval.
- Chose a modular architecture to simplify future extensions.

---

# Current Limitations

- OCR accuracy depends on scan quality.
- Very complex engineering drawings may generate false positives.
- DWG support is an extension point.
- Layout-heavy drawings can reduce retrieval quality.
- Retrieval quality depends on extracted text.

---

# Future Improvements

- Full DWG parser
- Visual delta markup
- Better OCR
- Layout-aware retrieval
- Vector database integration
- Local LLM support
- Multi-document comparison
- Improved evaluation datasets

---

# Screenshots

Add screenshots here after deployment.

### Home Page

```
images/home.png
```

### Delta Report

```
images/delta_report.png
```

### Grounded Chat

```
images/chat.png
```

---

# 🌐 Live Demo

Streamlit Deployment

```
https://document-delta-grounded-chat-qzpwmzz2xx7pwatq2jy3do.streamlit.app/
```

---

# Author

**Mohsin Iqubal**

Master of Computer Applications (MCA)

Tezpur University

GitHub

https://github.com/mohsiniqubal

LinkedIn

https://www.linkedin.com/in/mohsin-iqubal-805145129/

---

# License

This project was developed for educational and assessment purposes.

---

# Acknowledgements

Developed as part of the **Applied AI Engineer – Document Delta & Grounded Chat** technical assignment.

The project demonstrates:

- Format-agnostic document processing
- Canonical document modeling
- Structured delta detection
- Grounded retrieval
- Modular LLM integration
- Evaluation-ready architecture
