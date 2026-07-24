# 📄 Document Delta & Grounded Chat

An end-to-end AI-powered system for comparing engineering document revisions, detecting document changes, generating structured delta reports, and answering user questions using grounded document context.

---

# Overview

This project was developed as part of an Applied AI Engineer assignment.

The system compares two engineering document revisions, converts them into a canonical document representation, detects document changes, generates Markdown and JSON reports, and provides a grounded chat interface for querying document content.

The architecture is modular, allowing additional document formats and LLM providers to be integrated with minimal changes.

---

# Key Features

- ✅ Native PDF ingestion
- ✅ Canonical document representation
- ✅ Modular adapter architecture
- ✅ Delta alignment engine
- ✅ Delta detection engine
- ✅ Markdown report generation
- ✅ JSON report generation
- ✅ Grounded chat interface
- ✅ Swappable LLM interface
- ✅ Structured logging
- ✅ Execution tracing
- ✅ Evaluation framework
- ✅ Extensible project architecture

---

# Project Structure

```text
delta-chat/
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
              Markdown / JSON Report
                           │
                           ▼
                 Grounded Chat Interface
                           │
                           ▼
          Logging • Tracing • Evaluation
```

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
git clone <YOUR_GITHUB_REPOSITORY>

cd delta-chat
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Application

Execute:

```bash
python main.py
```

The application will:

- Load engineering PDFs
- Convert them into canonical documents
- Detect document differences
- Generate Markdown and JSON reports
- Start the grounded chat interface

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

Example questions

```text
compressor

anti surge

instrument air

nitrogen

26-FV-9038

control valve
```

The system searches indexed document content and generates a grounded response using the retrieved context.

---

# LLM Configuration

The project uses a swappable `LLMClient` interface.

If an `OPENAI_API_KEY` is available in a local `.env` file, the application can connect to the OpenAI API.

If no API key is configured, the application automatically falls back to a context-based response, allowing the project to run without external credentials.

---

# Evaluation

The evaluation module compares predicted document changes against a ground-truth dataset.

Current metrics include:

- Precision
- Recall
- F1 Score

Meaningful metric values require a manually curated ground-truth dataset. The included sample dataset demonstrates the evaluation workflow and can be extended for more comprehensive benchmarking.

---

# Logging & Observability

The application records:

- Application logs
- Processing stages
- Execution timings
- Delta generation events

Log file:

```text
logs/app.log
```

---

# Design Decisions

- Canonical representation separates document parsing from downstream processing.
- Adapter-based ingestion supports future document formats.
- Delta detection is independent from document ingestion.
- The PDF parser groups nearby words into line-level elements to improve delta quality.
- Chat uses retrieval before response generation.
- LLM integration is isolated behind a common interface.

---

# Current Limitations

- Native PDF support is implemented.
- Scanned PDF OCR support is basic.
- DWG ingestion is an extension point and is not fully implemented.
- Delta detection relies on text extraction and spatial heuristics.
- Engineering drawings with fragmented text or significant layout changes may still produce false positives.
- The evaluation dataset is currently limited.

---

# Future Improvements

- Enhanced OCR support for scanned PDFs
- DWG parser integration
- Layout-aware alignment
- Semantic similarity matching
- Vector database retrieval
- Cloud-hosted or local LLM integration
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

A sample configuration is included in `.env.example`.

---

# Screenshots

You can add screenshots here after running the application.

Suggested images:

- Application output
- Delta report
- Grounded chat

Example:

```text
assets/

main_output.png

delta_report.png

grounded_chat.png
```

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

This project was implemented as part of an Applied AI Engineer technical assignment and demonstrates a modular approach to engineering document comparison, grounded retrieval, and evaluation.