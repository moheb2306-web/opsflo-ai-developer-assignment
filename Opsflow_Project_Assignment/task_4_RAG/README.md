# Maintenance RAG Assistant

A small chatbot that answers maintenance questions from `.txt` documents.
It shows the retrieved chunks first, then an answer written by Grok (xAI).

## How it works
load files -> split into chunks -> embeddings -> ChromaDB -> top 3 chunks -> Grok -> answer + log

| File | Job |
|---|---|
| document_loader.py | Reads the .txt files and adds metadata |
| chunking.py | Splits text (400 characters, 80 overlap) |
| embeddings.py | Local model `all-MiniLM-L6-v2` |
| vector_store.py | Stores chunks in ChromaDB (cosine) |
| retriever.py | Top-3 search, scores, optional file filter |
| llm_handler.py | Sends context and question to Grok |
| main.py | Runs everything and writes the log |

## Setup
    python -m venv venv
    venv\Scripts\activate          # Mac/Linux: source venv/bin/activate
    pip install -r requirements.txt

Create an API key at https://console.x.ai and put it in `.env`:

    XAI_API_KEY=your_key
    GROK_MODEL=grok-4.3

The first run downloads the embedding model, so it needs internet.

## Run
    python main.py
    python main.py troubleshooting.txt    # search one document only

Every question, retrieved chunk, source, score and answer is saved in
`logs/retrieval_logs.json`.

## Test questions
Supported: "Why is my conveyor belt vibrating?", "Motor temperature is unusually high",
"What must I do before repairing a machine?"

Unsupported (should answer "I don't know based on the available documents."):
"What is the salary of a technician?", "How do I repair a hydraulic press?"

## Notes
- The documents are short sample data written for this assignment, not real manuals.
- Package names: Grok uses `langchain-xai`. Document loaders come with `langchain-community`.
