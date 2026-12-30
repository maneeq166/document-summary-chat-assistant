# pdf-summarizer

An AI-powered document assistant that uploads PDF, DOCX, or image files, generates multi-level summaries with key points, and enables a conversational chat interface to ask questions about document content. Built with a Retrieval-Augmented Generation (RAG) architecture.

## Features

- **Multi-format support** — Upload PDFs, DOCX files, or images (PNG/JPG/JPEG)
- **Auto-summarization** — Generates short (~150 words), medium (~300 words), and long (~500 words) summaries plus 8–15 key points
- **RAG chat** — Ask questions about the document and get answers grounded in the actual content
- **Session-based history** — Conversation history persists per session and document
- **OCR support** — Extracts text from images via OCR.space API

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | FastAPI |
| Frontend | Streamlit |
| LLM | Meta Llama 3.1 8B Instruct (HuggingFace) |
| Embeddings | sentence-transformers/all-MiniLM-L6-v2 |
| Vector Store | FAISS |
| Database | SQLite |
| Orchestration | LangChain |

## Prerequisites

- Python >= 3.11
- A [HuggingFace](https://huggingface.co/) account with an API token
- An [OCR.space](https://ocr.space/) API key (for image uploads)

## Installation

```bash
# Clone the repository
git clone <repo-url>
cd pdfsumm

# Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate    # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root:

```
HF_TOKEN=your_huggingface_token
OCR_SPACE_API_KEY=your_ocr_space_key
```

## Running the App

Two processes must run simultaneously:

```bash
# Terminal 1 — FastAPI backend (port 8000)
uvicorn main:app --reload --port 8000

# Terminal 2 — Streamlit frontend
streamlit run app.py
```

Then open [http://localhost:8501](http://localhost:8501) in your browser.

## Usage

1. **Upload** a document through the Streamlit sidebar.
2. View the auto-generated **short, medium, and long summaries** and **key points**.
3. **Ask questions** about the document in the chat input at the bottom.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/upload` | Upload a file (`multipart/form-data`). Returns document ID, chunk count, and summary. |
| `POST` | `/chat` | Send a question. Body: `{ document_id, session_id, question }`. Returns `{ answer }`. |

## Project Structure

```
.
├── app.py                  # Streamlit frontend
├── main.py                 # FastAPI entry point
├── database/
│   ├── database.py         # SQLite operations
│   └── document.db
├── models/
│   └── schemas.py          # Pydantic request models
├── routes/
│   ├── chat.py             # /chat endpoint
│   └── upload.py           # /upload endpoint
├── services/
│   ├── chat.py             # RAG retrieval + LLM invocation
│   ├── chunker.py          # Text chunking
│   ├── cleaner.py          # Text cleaning
│   ├── extractor.py        # Upload orchestrator
│   ├── llm.py              # LLM setup
│   ├── processor.py        # PDF/DOCX/Image processors
│   ├── summarizer.py       # Multi-level summarization
│   └── vector_store.py     # FAISS vector store
├── storage/
│   ├── uploads/
│   └── vectorstores/
└── utils/
    ├── constants.py
    └── helpers.py
```

## License

MIT
