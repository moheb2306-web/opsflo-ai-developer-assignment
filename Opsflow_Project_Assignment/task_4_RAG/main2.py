"""Maintenance RAG assistant. Run: python main.py"""
import json
import sys
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

from chunking import split_documents
from document_loader import load_documents
from embeddings import get_embedding_model
from llm_handler import generate_answer, get_llm
from retriever import retrieve_chunks
from vector_store import build_vector_store

LOG_FILE = Path(__file__).parent / "logs" / "retrieval_logs.json"


def save_log(question, chunks, answer):
    LOG_FILE.parent.mkdir(exist_ok=True)

    logs = []
    if LOG_FILE.exists():
        logs = json.loads(LOG_FILE.read_text(encoding="utf-8"))

    logs.append({
        "time": datetime.now().isoformat(timespec="seconds"),
        "question": question,
        "retrieved_chunks": chunks,
        "answer": answer,
    })
    LOG_FILE.write_text(json.dumps(logs, indent=2), encoding="utf-8")


def main():
    load_dotenv(Path(__file__).parent / ".env")
    llm = get_llm()  # check the API key before doing the slow work

    # Optional: python main.py troubleshooting.txt  (search one file only)
    file_name = sys.argv[1] if len(sys.argv) > 1 else None

    print("Preparing documents...")
    chunks = split_documents(load_documents())
    store = build_vector_store(chunks, get_embedding_model())
    print(f"Stored {len(chunks)} chunks. Ask a question, or type 'exit'.")

    while True:
        question = input("\nYour question: ").strip()
        if question.lower() in ("exit", "quit"):
            break
        if not question:
            continue

        found = retrieve_chunks(store, question, file_name)
        if not found:
            print("No chunks found. Check the file name.")
            continue

        print("\nRetrieved chunks")
        for number, chunk in enumerate(found, start=1):
            print(f"\nChunk {number} - {chunk['source']} (score {chunk['score']})")
            print(chunk["text"])

        try:
            answer = generate_answer(llm, question, found)
        except Exception as error:
            print(f"\nGrok request failed: {error}")
            continue

        print(f"\nGenerated answer\n{answer}")
        save_log(question, found, answer)


if __name__ == "__main__":
    main()
