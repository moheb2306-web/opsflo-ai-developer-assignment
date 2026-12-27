"""Step 6: ask Grok to answer using only the retrieved chunks."""
import os

from langchain_xai import ChatXAI

SYSTEM_PROMPT = """You are a maintenance assistant.
Answer ONLY from the context below. Keep it short and practical.
If the context does not contain the answer, reply exactly:
"I don't know based on the available documents."
Never guess, especially about safety."""


def get_llm():
    if not os.getenv("XAI_API_KEY"):
        raise SystemExit("XAI_API_KEY is missing. Add it to the .env file.")

    return ChatXAI(model=os.getenv("GROK_MODEL", "grok-4.3"), temperature=0)


def generate_answer(llm, question, chunks):
    context = "\n\n".join(f"[{c['source']}]\n{c['text']}" for c in chunks)

    response = llm.invoke([
        ("system", SYSTEM_PROMPT),
        ("human", f"Context:\n{context}\n\nQuestion: {question}"),
    ])
    return response.content
