from langchain_groq import ChatGroq

from config import (
    GROQ_API_KEY,
    MODEL_NAME,
    TEMPERATURE
)

if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY not found. Check your .env file."
    )

# Initialize Groq LLM
llm = ChatGroq(
    model=MODEL_NAME,
    temperature=TEMPERATURE,
    api_key=GROQ_API_KEY
)