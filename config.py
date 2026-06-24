"""
LLM configuration.
(Same as notebook Cell 5, EXCEPT the API key is now loaded from .env
instead of being hardcoded — this is a required security fix.)
"""

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    temperature=0,
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile",
)

if __name__ == "__main__":
    # quick sanity check, same as notebook cell 5
    result = llm.invoke("What is langchain")
    print(result.content)
