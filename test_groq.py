import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq


# Load variables from .env
load_dotenv()


# Create the Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)


# Send a simple test question
response = llm.invoke(
    "What is Retrieval-Augmented Generation? Give a short answer."
)


print("LLM Response:")
print(response.content)