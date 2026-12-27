import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from models import Classification
from prompt import prompt

load_dotenv()

llm = ChatGoogleGenerativeAI(model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"))

# prompt -> Gemini -> Classification object
chain = prompt | llm.with_structured_output(Classification, method="json_schema")


def classify(complaint):
    return chain.invoke({"complaint": complaint})
