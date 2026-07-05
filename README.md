# Local AI Study Assistant

A private, local-first AI-powered study assistant with RAG, voice I/O, and teaching tools.

## Features

- **Chat with AI**: Interactive AI tutor with conversation memory
- **Document Processing**: Upload PDFs, DOCX, PPTX, TXT files
- **RAG Pipeline**: Semantic search using local embeddings
- **Voice I/O**: Speech-to-text and text-to-speech
- **Teaching Tools**: Quiz generation, flashcards, answer evaluation
- **Visualization**: Mind maps and concept graphs
- **Session Management**: Persistent conversation history

## Quick Start

```bash
# Backend
cd backend
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your settings
python main.py

# Frontend
cd frontend
npm install
npm run dev
```

## Requirements

- Python 3.10+
- Node.js 18+
- Ollama (for local LLM)
- 8GB+ RAM recommended

## To Be Developed (Pending)

- **Production hardening**: improve error handling and resilience across document processing, RAG retrieval, and LLM calls.
- **Background jobs**: move long-running tasks (embedding / parsing large documents) off the request path.
- **Streaming responses**: stream partial chat/teaching outputs to the frontend for better UX.
- **Better observability**: add structured logs + tracing for end-to-end request debugging.
- **More document types & formatting**: extend processors and improve layout fidelity for extracted content.

