# Document Delta & Grounded Chat

An end-to-end AI-powered system for comparing engineering document revisions, detecting meaningful document changes, generating structured delta reports, and answering user questions using grounded document context.

---

# Project Objective

The objective of this project is to automate the comparison of engineering document revisions by converting documents into a canonical representation, detecting Added, Removed, and Modified content, generating structured reports, and enabling grounded question answering over processed documents.

---

# Overview

This project was developed as part of an Applied AI Engineer technical assignment.

The application compares two engineering document revisions, extracts document content into a common canonical format, identifies differences between revisions, generates Markdown and JSON reports, and provides a grounded chat interface for querying document content.

The architecture is modular, allowing additional document formats and LLM providers to be integrated with minimal changes.

---

# Key Features

- Native PDF ingestion
- Canonical document representation
- Modular adapter architecture
- Delta alignment engine
- Delta detection engine
- Markdown report generation
- JSON report generation
- Grounded chat interface
- Swappable LLM interface
- Structured logging
- Execution tracing
- Evaluation framework

---

# Project Structure

```text
document-delta-grounded-chat/
│
├── data/
│   ├── outputs/
│   │   ├── delta_report.json
│   │   └── delta_report.md
│   │
│   ├── samples/
│   │   ├── Lift Gas compressor-P&ID.pdf
│   │   └── Export Gas Compressor-P&ID (1).pdf
│   │
│   └── ground_truth.json
│
├── logs/
│   └── app.log
│
├── src/
│   ├── canonical/
│   ├── chat/
│   ├── delta/
│   ├── eval/
│   ├── ingest/
│   ├── observability/
│   └── utils/
│
├── tests/
│
├── main.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

# System Architecture

```text
Engineering PDFs
        │
        ▼
PDF Ingestion Adapter
        │
        ▼
Canonical Document Model
        │
        ▼
Delta Alignment Engine
        │
        ▼
Delta Detection Engine
        │
        ▼
Markdown / JSON Reports
        │
        ▼
Grounded Chat
        │
        ▼
Logging • Tracing • Evaluation
```

---

# Workflow

1. Load engineering PDF revisions.
2. Extract document content.
3. Convert documents into a canonical representation.
4. Group extracted text into meaningful elements.
5. Align document elements.
6. Detect Added, Removed and Modified content.
7. Generate Markdown and JSON reports.
8. Build a searchable document index.
9. Answer user questions using grounded retrieval.

---

# Technologies Used

- Python 3.11+
- PyMuPDF
- pytesseract
- Pillow
- python-dotenv
- OpenAI SDK (optional)
- LangChain (future integration)
- pytest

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

# Running the Application

```bash
python main.py
```

The application will:

- Load engineering PDFs
- Build canonical documents
- Detect document differences
- Generate reports
- Launch the grounded chat interface

---

# Running Evaluation

```bash
python -m src.eval.run_eval
```

The evaluation framework reports:

- Precision
- Recall
- F1 Score

---

# Sample Output

Example console output:

```text
DELTA SUMMARY

Total Changes : 243

Added         : 112

Removed       : 121

Modified      : 10
```

Generated files:

```text
data/outputs/delta_report.md

data/outputs/delta_report.json

logs/app.log
```

---

# Grounded Chat

Example queries:

```text
compressor

anti surge

instrument air

nitrogen

26-FV-9038

control valve
```

The chat searches indexed document content and returns responses based on the retrieved context.

---

# LLM Configuration

The project uses a swappable `LLMClient` interface.

If an `OPENAI_API_KEY` is provided in a local `.env` file, the application can use the OpenAI API.

If no API key is configured, the application falls back to a context-based response, allowing the project to run without external credentials.

---

# Evaluation

The evaluation framework compares predicted document changes against a ground-truth dataset.

Metrics supported:

- Precision
- Recall
- F1 Score

Meaningful benchmark values require a manually curated ground-truth dataset.

---

# Logging & Observability

The application records:

- Application logs
- Processing stages
- Execution timings
- Delta generation events

Logs are stored in:

```text
logs/app.log
```

---

# Design Decisions

- Canonical representation separates ingestion from downstream processing.
- Adapter-based architecture simplifies support for additional document formats.
- Delta detection is independent of document parsing.
- The PDF parser groups nearby words into line-level elements to improve comparison quality.
- Chat retrieves relevant document content before generating responses.
- LLM integration is isolated behind a common interface.

---

# Current Limitations

- Native PDF support is implemented.
- Basic OCR support for scanned PDFs.
- DWG ingestion is an extension point and is not fully implemented.
- Delta detection relies primarily on text extraction and spatial heuristics.
- Engineering drawings with fragmented annotations may still produce false positives.
- The evaluation dataset is currently limited.

---

# Future Improvements

- Enhanced OCR support
- DWG parser integration
- Layout-aware alignment
- Semantic similarity matching
- Vector database retrieval
- Cloud-hosted and local LLM integration
- Visual document comparison
- Expanded evaluation datasets
- Web-based user interface

---

# Requirements

```text
PyMuPDF
pytesseract
Pillow
python-dotenv
openai
langchain
pytest
```

---

# Environment Variables

Create a local `.env` file only if you intend to use the OpenAI API.

Example:

```text
OPENAI_API_KEY=your_api_key_here
```

Do **not** commit the `.env` file.

A sample configuration is provided in `.env.example`.

---

# Author

**Mohsin Iqubal**

Master of Computer Applications (MCA)

Tezpur University

---

# License

This project was developed for educational and assessment purposes.

---

# Acknowledgements

This project was implemented as part of an Applied AI Engineer technical assignment and demonstrates a modular approach to engineering document comparison, grounded retrieval, evaluation, and extensible system design.

This project was implemented as part of an Applied AI Engineer technical assignment and demonstrates a modular approach to engineering document comparison, grounded retrieval, evaluation, and extensible system design.
