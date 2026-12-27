"""Step 1: read every .txt file from the documents folder."""

from pathlib import Path
from langchain_community.document_loaders import TextLoader, PyPDFLoader

DOCS_FOLDER = Path(__file__).parent / "documents"


def load_documents():
    documents = []

    for path in sorted(DOCS_FOLDER.iterdir()):

        # Load TXT files
        if path.suffix.lower() == ".txt":
            docs = TextLoader(str(path), encoding="utf-8").load()

        # Load PDF files
        elif path.suffix.lower() == ".pdf":
            docs = PyPDFLoader(str(path)).load()

        else:
            continue

        # Add metadata
        for doc in docs:
            doc.metadata = {
                "document_name": path.name,
                "document_type": path.suffix.lower().lstrip("."),
                "source_path": str(path),
                "page": doc.metadata.get("page", 0) + 1
                if path.suffix.lower() == ".pdf"
                else None,
            }

        documents.extend(docs)
        print(f"Loaded {path.name}")

    if not documents:
        raise SystemExit(f"No TXT or PDF files found in {DOCS_FOLDER}")

    return documents