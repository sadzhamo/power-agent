from langchain_openai import ChatOpenAI
import os

os.environ["OPENAI_API_KEY"] = ""

llm = ChatOpenAI(
    model="gpt-5-nano",
    temperature=0,
    max_tokens=60000,
    timeout=None,
    max_retries=2
)
