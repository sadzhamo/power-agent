from langchain_openai import ChatOpenAI
import os

os.environ["OPENAI_API_KEY"] = ""

llm = ChatOpenAI(
    model="gpt-5.1",
    temperature=0,
    max_tokens=120000,
    timeout=None,
    max_retries=2
)
